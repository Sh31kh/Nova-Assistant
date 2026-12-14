
# tools.py
"""tools.py — Phase 1 tool implementations, config-driven."""

import subprocess
import webbrowser
import urllib.parse
import os
import time
import ctypes
from ctypes import wintypes
from browser_client import browser_request

import keyboard
from spotify_client import send_command

_cfg = None

BROWSER_PROCESSES = {
    "opera.exe",
    "chrome.exe",
    "msedge.exe",
    "firefox.exe",
    "brave.exe",
    "vivaldi.exe",
}


def configure(cfg):
    global _cfg
    _cfg = cfg


def _get_active_browser_path() -> str | None:
    """Return the executable path of the foreground browser, if supported."""
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32

    user32.GetForegroundWindow.restype = wintypes.HWND

    user32.GetWindowThreadProcessId.argtypes = [
        wintypes.HWND,
        ctypes.POINTER(wintypes.DWORD),
    ]
    user32.GetWindowThreadProcessId.restype = wintypes.DWORD

    hwnd = user32.GetForegroundWindow()
    if not hwnd:
        return None

    pid = wintypes.DWORD()
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))

    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

    kernel32.OpenProcess.restype = wintypes.HANDLE
    kernel32.OpenProcess.argtypes = [
        wintypes.DWORD,
        wintypes.BOOL,
        wintypes.DWORD,
    ]

    kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
    kernel32.QueryFullProcessImageNameW.argtypes = [
        wintypes.HANDLE,
        wintypes.DWORD,
        wintypes.LPWSTR,
        ctypes.POINTER(wintypes.DWORD),
    ]

    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel32.CloseHandle.restype = wintypes.BOOL

    process = kernel32.OpenProcess(
        PROCESS_QUERY_LIMITED_INFORMATION,
        False,
        pid.value,
    )

    if not process:
        return None

    try:
        buffer = ctypes.create_unicode_buffer(1024)
        size = wintypes.DWORD(len(buffer))

        success = kernel32.QueryFullProcessImageNameW(
            process,
            0,
            buffer,
            ctypes.byref(size),
        )

        if not success:
            return None

        executable_path = buffer.value
        process_name = os.path.basename(executable_path).lower()

        if process_name not in BROWSER_PROCESSES:
            return None

        return executable_path

    finally:
        kernel32.CloseHandle(process)


def browser_close_tab() -> dict:
    """Close the selected tab in the foreground browser."""
    browser_path = _get_active_browser_path()

    print(f"[browser] Detected foreground browser: {browser_path}")

    if browser_path is None:
        return {
            "success": False,
            "message": "No supported browser is currently in the foreground.",
        }

    try:
        keyboard.send("ctrl+w")
    except Exception as e:
        return {
            "success": False,
            "message": f"Couldn't close the browser tab: {e}",
        }

    return {
        "success": True,
        "message": "Closed the current browser tab.",
    }


def browser_close_named_tab(target: str, close_all: bool = False) -> dict:
    """Find matching tabs and safely handle ambiguous selections."""

    result = browser_request(
        "find_tabs",
        {"target": target},
        timeout=5,
    )

    if not result.get("success"):
        return {
            "success": False,
            "message": f"Couldn't retrieve browser tabs: {result.get('error', 'Unknown error')}",
        }

    matches = result.get("tabs", [])

    if not matches:
        return {
            "success": False,
            "message": f"I couldn't find any tabs matching {target}.",
        }

    # Explicitly requested all matching tabs.
    if close_all:
        closed = 0

        for tab in matches:
            response = browser_request(
                "close_tab",
                {
                    "browser": tab["browser"],
                    "tab_id": tab["id"],
                },
                timeout=5,
            )

            if response.get("success"):
                closed += 1

        return {
            "success": closed == len(matches),
            "message": (
                f"Closed {closed} of {len(matches)} matching tabs."
            ),
        }

    browsers = {}

    for tab in matches:
        browsers.setdefault(tab["browser"], []).append(tab)

    # Multiple browsers: ask which browser first.
    if len(browsers) > 1:
        descriptions = []

        for browser, tabs in browsers.items():
            titles = ", ".join(
                tab["title"] or "Untitled tab"
                for tab in tabs
            )
            browser_name = browser.title()
            descriptions.append(f"{browser_name}: {titles}")

        return {
            "success": False,
            "requires_selection": True,
            "selection_type": "browser",
            "matches": matches,
            "message": (
                f"I found matching tabs in {len(browsers)} browsers. "
                "Which browser should I use? "
                + ". ".join(descriptions)
            ),
        }

    # Only one browser, but multiple matching tabs.
    browser, browser_tabs = next(iter(browsers.items()))

    if len(browser_tabs) > 1:
        descriptions = [
            f"{i}. {tab['title'] or 'Untitled tab'}"
            for i, tab in enumerate(browser_tabs, start=1)
        ]

        return {
            "success": False,
            "requires_selection": True,
            "selection_type": "tab",
            "matches": browser_tabs,
            "message": (
                f"I found {len(browser_tabs)} matching tabs in "
                f"{browser.title()}. Which one should I close? "
                + ". ".join(descriptions)
            ),
        }

    # Exactly one match: close it directly.
    tab = browser_tabs[0]

    response = browser_request(
        "close_tab",
        {
            "browser": tab["browser"],
            "tab_id": tab["id"],
        },
        timeout=5,
    )

    if response.get("success"):
        return {
            "success": True,
            "message": f"Closed your {target} tab.",
        }

    return {
        "success": False,
        "message": response.get(
            "error",
            "Couldn't close that tab. Please refresh the matches.",
        ),
    }


def browser_close_all_tabs() -> dict:
    """Close the foreground browser window and reopen it with a blank tab."""
    browser_path = _get_active_browser_path()

    if browser_path is None:
        return {
            "success": False,
            "message": "No supported browser is currently in the foreground.",
        }

    try:
        keyboard.send("ctrl+shift+w")

        # Allow the browser window to close before reopening it.
        time.sleep(0.7)

        subprocess.Popen([
            browser_path,
            "--new-window",
            "about:blank",
        ])

    except Exception as e:
        return {
            "success": False,
            "message": f"Couldn't close and reopen the browser: {e}",
        }

    return {
        "success": True,
        "message": "Closed all tabs in the current browser window and opened a fresh window.",
    }


def open_application(application: str) -> dict:
    if _cfg is None:
        return {"success": False, "message": "Tools not configured — call configure(cfg) at startup."}

    target = _cfg.app_open_path(application)
    if target is None:
        return {
            "success": False,
            "message": f"{application} isn't in my configured app list. Add it to config.yaml.",
        }

    args = _cfg.app_open_args(application)

    try:
        if args:
            subprocess.Popen([target, *args])
        else:
            os.startfile(target)
    except FileNotFoundError:
        return {
            "success": False,
            "message": f"Couldn't find {application} at its configured path — check config.yaml.",
        }
    except Exception as e:
        return {"success": False, "message": f"Failed to open {application}: {e}"}

    return {"success": True, "message": f"Opened {application}."}


def close_application(application: str) -> dict:
    if _cfg is None:
        return {"success": False, "message": "Tools not configured — call configure(cfg) at startup."}

    process_name = _cfg.app_close_process(application)
    if process_name is None:
        return {
            "success": False,
            "message": f"{application} isn't in my configured app list. Add it to config.yaml.",
        }

    try:
        result = subprocess.run(
            ["taskkill", "/IM", process_name, "/F"],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except Exception as e:
        return {"success": False, "message": f"Failed to close {application}: {e}"}

    if result.returncode != 0:
        return {
            "success": False,
            "message": f"{application} doesn't appear to be running.",
        }

    return {"success": True, "message": f"Closed {application}."}


def browser_search(query: str) -> dict:
    try:
        encoded = urllib.parse.quote_plus(query)
        webbrowser.open(f"https://www.google.com/search?q={encoded}")
    except Exception as e:
        return {"success": False, "message": f"Couldn't perform the search: {e}"}

    return {"success": True, "message": f"Searched for: {query}"}


def unsupported_request(reason: str) -> dict:
    return {"success": False, "message": f"I can't do that yet: {reason}"}


def browser_open_site(site: str) -> dict:
    if _cfg is None:
        return {"success": False, "message": "Tools not configured — call configure(cfg) at startup."}

    url = _cfg.site_url(site)
    if url is None:
        return {
            "success": False,
            "message": f"{site} isn't in my configured sites. Add it to config.yaml, or I can search for it instead.",
        }

    try:
        webbrowser.open(url)
    except Exception as e:
        return {"success": False, "message": f"Failed to open {site}: {e}"}

    return {"success": True, "message": f"Opened {site}."}


# Spotify tools

def _spotify_command(command: str, success_message: str, error_message: str) -> dict:
    result = send_command(command)

    if not result.get("success"):
        return {
            "success": False,
            "message": f"{error_message}: {result.get('error', 'unknown error')}",
        }

    return {"success": True, "message": success_message}


def spotify_play() -> dict:
    return _spotify_command("play", "Playing.", "Couldn't play Spotify")


def spotify_pause() -> dict:
    return _spotify_command("pause", "Paused.", "Couldn't pause Spotify")


def spotify_next() -> dict:
    return _spotify_command("next", "Skipped to next track.", "Couldn't skip")


def spotify_previous() -> dict:
    return _spotify_command("previous", "Went back a track.", "Couldn't go back a track")


def spotify_restart() -> dict:
    return _spotify_command("restart", "Restarted the current track.", "Couldn't restart the track")


def spotify_repeat_track() -> dict:
    return _spotify_command("repeat_track", "Repeating the current track.", "Couldn't enable track repeat")


def spotify_repeat_context() -> dict:
    return _spotify_command("repeat_context", "Repeating the current playlist or album.", "Couldn't enable playlist repeat")


def spotify_repeat_off() -> dict:
    return _spotify_command("repeat_off", "Repeat is off.", "Couldn't disable repeat")


def spotify_shuffle_on() -> dict:
    return _spotify_command("shuffle_on", "Shuffle enabled.", "Couldn't enable shuffle")


def spotify_shuffle_off() -> dict:
    return _spotify_command("shuffle_off", "Shuffle disabled.", "Couldn't disable shuffle")


TOOL_REGISTRY = {
    "open_application": open_application,
    "close_application": close_application,
    "browser_search": browser_search,
    "browser_open_site": browser_open_site,
    "browser_close_tab": browser_close_tab,
    "browser_close_all_tabs": browser_close_all_tabs,
    "spotify_play": spotify_play,
    "spotify_pause": spotify_pause,
    "spotify_next": spotify_next,
    "spotify_previous": spotify_previous,
    "spotify_restart": spotify_restart,
    "spotify_repeat_track": spotify_repeat_track,
    "spotify_repeat_context": spotify_repeat_context,
    "spotify_repeat_off": spotify_repeat_off,
    "spotify_shuffle_on": spotify_shuffle_on,
    "spotify_shuffle_off": spotify_shuffle_off,
    "unsupported_request": unsupported_request,
    "browser_close_named_tab": browser_close_named_tab,
}
