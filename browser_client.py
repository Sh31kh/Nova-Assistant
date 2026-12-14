
"""Local WebSocket bridge for multiple NOVA browser connections."""

import asyncio
import concurrent.futures
import json
import threading
import uuid

from websockets.asyncio.server import serve
from browser_matching import find_matching_tabs

HOST = "127.0.0.1"
PORT = 8766

_browser_clients = {}
_pending = {}
_loop = None
_thread = None


async def _handle_client(websocket):
    browser = None

    origin = websocket.request.headers.get("Origin", "")
    if not origin.startswith("chrome-extension://"):
        await websocket.close(code=1008, reason="Unrecognised client")
        return

    try:
        async for raw in websocket:
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError:
                continue

            if msg.get("type") == "register":
                if msg.get("client") != "nova_browser":
                    await websocket.close(code=1008, reason="Invalid client")
                    return

                browser = msg.get("browser")

                if browser not in {"chrome", "opera"}:
                    await websocket.close(code=1008, reason="Unsupported browser")
                    return

                _browser_clients[browser] = websocket
                print(f"[browser] {browser.title()} registered.")
                continue

            if msg.get("type") == "response":
                future = _pending.get(msg.get("request_id"))

                if future is not None and not future.done():
                    future.set_result(msg)

    except Exception as e:
        print(f"[browser] Connection error: {e}")

    finally:
        if browser and _browser_clients.get(browser) is websocket:
            del _browser_clients[browser]
            print(f"[browser] {browser.title()} disconnected.")


async def _server_main():
    async with serve(_handle_client, HOST, PORT):
        print(f"[browser] Bridge ready on ws://{HOST}:{PORT}")
        await asyncio.Future()


async def _request_one(websocket, command, args, timeout):
    request_id = uuid.uuid4().hex
    future = asyncio.get_running_loop().create_future()
    _pending[request_id] = future

    try:
        await websocket.send(json.dumps({
            "type": "command",
            "request_id": request_id,
            "command": command,
            "args": args
        }))

        return await asyncio.wait_for(future, timeout=timeout)

    except asyncio.TimeoutError:
        return {"success": False, "error": "Browser request timed out"}

    except Exception as e:
        return {"success": False, "error": str(e)}

    finally:
        _pending.pop(request_id, None)


async def _browser_request_async(command, args, timeout):
    if command == "get_tabs":
        clients = list(_browser_clients.items())

        if not clients:
            return {
                "success": False,
                "error": "No browser extensions connected"
            }

        results = await asyncio.gather(*[
            _request_one(ws, "get_tabs", {}, timeout)
            for _, ws in clients
        ])

        tabs = []
        errors = []

        for (browser, _), result in zip(clients, results):
            if result.get("success"):
                for tab in result.get("tabs", []):
                    tab["browser"] = browser
                    tabs.append(tab)
            else:
                errors.append(f"{browser}: {result.get('error')}")

        return {
            "success": bool(tabs) or not errors,
            "tabs": tabs,
            "errors": errors
        }


    if command == "find_tabs":
        result = await _browser_request_async("get_tabs", {}, timeout)

        if not result.get("success"):
            return result

        matches = find_matching_tabs(
            result.get("tabs", []),
            args.get("target", "")
        )

        return {
            "success": True,
            "tabs": matches,
            "count": len(matches),
            "errors": result.get("errors", [])
        }


    if command == "close_tab":
        browser = args.get("browser")
        tab_id = args.get("tab_id")

        if browser not in {"chrome", "opera"}:
            return {
                "success": False,
                "error": "Unsupported browser"
            }

        if not isinstance(tab_id, int) or isinstance(tab_id, bool):
            return {
                "success": False,
                "error": "Invalid tab ID"
            }

        websocket = _browser_clients.get(browser)

        if websocket is None:
            return {
                "success": False,
                "error": f"{browser} is not connected"
            }

        # Refresh tabs before closing to avoid acting on stale results.
        result = await _request_one(
            websocket,
            "get_tabs",
            {},
            timeout
        )

        if not result.get("success"):
            return result

        tab_exists = any(
            tab.get("id") == tab_id
            for tab in result.get("tabs", [])
        )

        if not tab_exists:
            return {
                "success": False,
                "error": "That tab no longer exists. Please refresh the matches."
            }

        return await _request_one(
            websocket,
            "close_tab",
            {"tab_id": tab_id},
            timeout
        )

    return {"success": False, "error": "Unsupported browser command"}


def browser_request(command, args=None, timeout=5.0):
    if command not in {"get_tabs", "find_tabs", "close_tab"}:
        return {"success": False, "error": "Unsupported browser command"}

    if _loop is None:
        return {"success": False, "error": "Browser bridge not running"}

    future = asyncio.run_coroutine_threadsafe(
        _browser_request_async(command, args or {}, timeout),
        _loop
    )

    try:
        return future.result(timeout=timeout + 2)

    except concurrent.futures.TimeoutError:
        future.cancel()
        return {"success": False, "error": "Browser bridge timed out"}


def start_browser_bridge_in_background():
    global _loop, _thread

    if _thread is not None and _thread.is_alive():
        return

    def _run():
        global _loop

        _loop = asyncio.new_event_loop()
        asyncio.set_event_loop(_loop)

        try:
            _loop.run_until_complete(_server_main())
        except Exception as e:
            print(f"[browser] Bridge failed: {e}")

    _thread = threading.Thread(target=_run, daemon=True)
    _thread.start()
