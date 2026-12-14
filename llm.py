
"""Ollama tool-calling wrapper — config-driven, not hardcoded."""

import requests

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "open_application",
            "description": (
                "Open an application on the user's computer. "
                "The application argument may be the application's normal name "
                "or a user-configured alias such as 'VAL'. "
                "Pass the application name or alias exactly as the user said it. "
                "Do not refuse because you do not know the application's Windows "
                "executable name or path; Nova resolves configured names and aliases."
            ),
            "parameters": {
                "type": "object",
                "properties": {"application": {"type": "string"}},
                "required": ["application"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "close_application",
            "description": (
                "Close an application on the user's computer. "
                "The application argument may be the application's normal name "
                "or a user-configured alias such as 'VAL'. "
                "Pass the application name or alias exactly as the user said it. "
                "Nova resolves configured names and aliases."
            ),
            "parameters": {
                "type": "object",
                "properties": {"application": {"type": "string"}},
                "required": ["application"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "browser_search",
            "description": "Search the given query on Google in the default browser",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "browser_open_site",
            "description": (
                "Open a specific known website directly (e.g. Google Sheets, "
                "YouTube, Netflix) rather than searching for it. Use this when "
                "the user names a specific site or service they want to go to, "
                "not when they want to search for something."
            ),
            "parameters": {
                "type": "object",
                "properties": {"site": {"type": "string"}},
                "required": ["site"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "browser_close_tab",
            "description": (
                "Close the currently selected tab in whichever supported "
                "browser window is currently focused. Use this when the user "
                "asks to close this tab, the current tab, or the active tab. "
                "Do not close the entire browser."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "browser_close_named_tab",
            "description": (
                "Find and close browser tabs matching a website, domain or page title. "
                "Use when the user names a specific website or page, such as "
                "'close my YouTube tab' or 'close my GitHub tab'. "
                "Set close_all to true ONLY when the user explicitly asks to close "
                "all matching tabs or uses a clear plural request. "
                "Do not use for requests to close the current or active tab."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "target": {
                        "type": "string",
                        "description": "The website, domain or page title to match."
                    },
                    "close_all": {
                        "type": "boolean",
                        "description": "True only when the user explicitly requests all matching tabs."
                    }
                },
                "required": ["target", "close_all"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "browser_close_all_tabs",
            "description": (
                "Close all tabs in the currently focused supported browser "
                "by closing its window, then reopen that same browser with "
                "a fresh blank tab. The browser must remain open afterwards. "
                "Use this when the user asks to close all tabs or every tab."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "unsupported_request",
            "description": (
                "Use when the user's request cannot be performed by any available tool."
            ),
            "parameters": {
                "type": "object",
                "properties": {"reason": {"type": "string"}},
                "required": ["reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_play",
            "description": "Resume or play music in Spotify.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_pause",
            "description": "Pause music in Spotify.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_next",
            "description": "Skip to the next track in Spotify.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_previous",
            "description": "Go back to the previous track in Spotify.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_restart",
            "description": (
                "Restart the currently playing song from the beginning. "
                "Use for requests such as 'restart this song', 'start the song again' "
                "or 'play this track from the beginning'. Do not use for repeat mode."
            ),
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_repeat_track",
            "description": (
                "Enable repeat-one mode in Spotify so the current song repeats. "
                "Use when the user asks to repeat or loop the current song."
            ),
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_repeat_context",
            "description": (
                "Enable repeat-context mode in Spotify so the current playlist, "
                "album or listening context repeats. Use when the user asks to "
                "repeat the playlist or album, not just the current song."
            ),
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_repeat_off",
            "description": (
                "Turn repeat mode off in Spotify, whether it is repeating one "
                "song or the current playlist/album."
            ),
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_shuffle_on",
            "description": "Enable shuffle mode in Spotify.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "spotify_shuffle_off",
            "description": "Disable shuffle mode in Spotify.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
]

SYSTEM_PROMPT = (
    "You control tools on the user's computer. "
    "Choose the tool that best matches the user's requested action. "

    "For application actions, pass the application name exactly as "
    "the user said it, including aliases or abbreviations. "
    "Nova will resolve configured aliases and application paths. "
    "Do not refuse an application request because you do not know "
    "the Windows executable name or path. "

    "Use browser_open_site when the user names a specific website or "
    "service to open directly. Use browser_search when they want to "
    "search for something. "

    "For browser tab management, distinguish between active tabs, "
    "named tabs and all tabs. "

    "Use browser_close_tab when the user asks to close this tab, "
    "the current tab or the active tab. "

    "Use browser_close_named_tab when the user identifies a website, "
    "domain or page title they want closed. Pass the identifying target. "
    "Set close_all to true only when the user explicitly asks to close "
    "all matching tabs. Otherwise set it to false. "

    "Python handles matching and selection. Never guess which matching "
    "tab the user intends. "

    "Use browser_close_all_tabs when the user asks to close every tab "
    "in the currently focused browser window. This must leave the browser "
    "open with a fresh blank tab. "

    "Never confuse closing all matching tabs with closing all browser tabs. "

    "For Spotify requests, distinguish carefully between these actions: "
    "spotify_restart restarts the current song from its beginning; "
    "spotify_repeat_track repeats the current song continuously; "
    "spotify_repeat_context repeats the current playlist or album; "
    "spotify_repeat_off disables repeat; "
    "spotify_shuffle_on enables shuffle; "
    "spotify_shuffle_off disables shuffle. "
    "Do not confuse restarting a song with enabling repeat. "
    "Use spotify_previous only when the user wants to go back to an "
    "earlier track, and spotify_next when they want to skip forward. "

    "If no available tool can perform the requested action, call "
    "unsupported_request with a brief explanation. "
    "Never substitute one tool for a different action. "
    "If the user's request contains multiple separate actions, only "
    "handle the first one and ignore the rest."
)


def get_tool_call(transcript: str, cfg) -> dict | None:
    """Returns the first tool call {"name": ..., "arguments": {}} or None.
    Model-generated message content is intentionally discarded."""
    try:
        resp = requests.post(
            cfg.ollama_url,
            json={
                "model": cfg.ollama_model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": transcript},
                ],
                "tools": TOOLS,
                "stream": False,
            },
            timeout=cfg.ollama_timeout,
        )
        resp.raise_for_status()
    except requests.RequestException as e:
        print(f"[llm] request failed: {e}")
        return None

    message = resp.json().get("message", {})
    calls = message.get("tool_calls")
    if not calls:
        return None

    first = calls[0]["function"]
    return {"name": first["name"], "arguments": first.get("arguments", {})}
