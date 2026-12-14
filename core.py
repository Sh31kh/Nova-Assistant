
from config import load_config
from audio import wait_for_press, record_until_release
from stt import transcribe
from llm import get_tool_call
from tools import TOOL_REGISTRY, configure as configure_tools
from time_tools import check_deterministic
from tts import speak
from app_state import state
from tray import run_tray, set_state
from logger import logger
from spotify_client import start_bridge_in_background
from browser_client import (
    start_browser_bridge_in_background,
    browser_request,
)
from urllib.parse import urlparse
import keyboard
import threading
import os
import time


FALLBACK_MESSAGE = "Sorry, I didn't understand that."

cfg = load_config()
configure_tools(cfg)

pending_selection = None


def _handle_quit():
    print("\nExiting.")
    os._exit(0)


keyboard.add_hotkey("f9", _handle_quit)


def _selection_message(selection_type, matches):
    if selection_type == "browser":
        browsers = {}

        for tab in matches:
            browsers.setdefault(tab["browser"], []).append(tab)

        descriptions = []

        for browser, tabs in browsers.items():
            titles = ", ".join(
                tab.get("title") or "Untitled tab"
                for tab in tabs
            )

            name = "Opera GX" if browser == "opera" else "Chrome"
            descriptions.append(f"{name}: {titles}")

        return (
            "I found matching tabs in multiple browsers. "
            "Which browser should I use? "
            + ". ".join(descriptions)
        )

    descriptions = [
        f"{i}. {tab.get('title') or 'Untitled tab'}"
        for i, tab in enumerate(matches, start=1)
    ]

    return (
        f"I found {len(matches)} matching tabs. "
        "Which one should I close? "
        + ". ".join(descriptions)
    )


def _close_selected_tab(tab):
    result = browser_request(
        "close_tab",
        {
            "browser": tab["browser"],
            "tab_id": tab["id"],
        },
        timeout=5,
    )

    if not result.get("success"):
        return None

    from urllib.parse import urlparse

    host = urlparse(tab.get("url", "")).hostname or ""

    if host:
        site = host.removeprefix("www.")
        return f"Closed your {site} tab."

    return "Closed the selected tab."



def _match_selection(answer, matches, selection_type):
    answer = answer.casefold().strip().rstrip(".,!?")

    if selection_type == "browser":
        if "opera" in answer:
            return "opera"

        if "chrome" in answer:
            return "chrome"

        return None

    number_words = {
        "first": 1, "one": 1,
        "second": 2, "two": 2,
        "third": 3, "three": 3,
        "fourth": 4, "four": 4,
        "fifth": 5, "five": 5,
    }

    for word, number in number_words.items():
        if answer == word or answer == f"the {word} one":
            if 1 <= number <= len(matches):
                return matches[number - 1]

    # Match a distinctive part of the tab title.
    for tab in matches:
        title = tab.get("title", "").casefold()

        if title and answer in title:
            return tab

    return None


def _handle_pending_selection(answer):
    global pending_selection

    answer = answer.casefold().strip()

    if answer in {"cancel", "never mind", "nevermind", "stop"}:
        pending_selection = None
        message = "Cancelled. Nothing was closed."
        print(message)
        speak(message, cfg)
        return

    selection_type = pending_selection["selection_type"]
    matches = pending_selection["matches"]
    target = pending_selection["target"]

    selection = _match_selection(
        answer,
        matches,
        selection_type,
    )

    if selection is None:
        message = _selection_message(selection_type, matches)
        print(message)
        speak(message, cfg)
        return

    # The user selected a browser.
    if selection_type == "browser":
        browser = selection

        browser_tabs = [
            tab for tab in matches
            if tab["browser"] == browser
        ]

        if not browser_tabs:
            message = "I couldn't find that browser in the current matches."
            print(message)
            speak(message, cfg)
            return

        if len(browser_tabs) > 1:
            pending_selection = {
                "selection_type": "tab",
                "matches": browser_tabs,
                "target": target,
                "browser": browser,
            }

            message = _selection_message("tab", browser_tabs)
            print(message)
            speak(message, cfg)
            return

        tab = browser_tabs[0]

    else:
        # The user selected a specific tab.
        tab = selection

    selected_browser = tab["browser"]

    # Attempt to close the exact selected tab.
    message = _close_selected_tab(tab)

    if message:
        pending_selection = None
        print(message)
        speak(message, cfg)
        logger.info(message)
        return

    # The tab may have disappeared. Refresh the matches.
    refreshed = browser_request(
        "find_tabs",
        {"target": target},
        timeout=5,
    )

    if not refreshed.get("success"):
        pending_selection = None
        message = "I couldn't refresh the browser tabs. Please try again."
        print(message)
        speak(message, cfg)
        return

    refreshed_matches = [
        item for item in refreshed.get("tabs", [])
        if item["browser"] == selected_browser
    ]

    if not refreshed_matches:
        pending_selection = None
        message = "Those matching tabs are no longer open."
        print(message)
        speak(message, cfg)
        return

    pending_selection = {
        "selection_type": "tab",
        "matches": refreshed_matches,
        "target": target,
        "browser": selected_browser,
    }

    message = (
        "That tab is no longer available. "
        "I've refreshed the matches. "
        + _selection_message("tab", refreshed_matches)
    )

    print(message)
    speak(message, cfg)


def handle_command():
    global pending_selection

    print(f"Hold {cfg.hotkey.upper()} to talk...")
    wait_for_press(cfg.hotkey)

    if not state.enabled:
        print("Nova is disabled — ignoring.")

        while keyboard.is_pressed(cfg.hotkey):
            time.sleep(0.05)

        return

    set_state("listening")
    audio = record_until_release(cfg.hotkey)
    set_state("idle")

    if audio.size == 0:
        print("No audio captured.")
        logger.info("No audio captured.")
        return

    text = transcribe(audio)

    print(f"Heard: \"{text}\"")
    logger.info(f"Heard: \"{text}\"")

    if not text:
        print(FALLBACK_MESSAGE)
        speak(FALLBACK_MESSAGE, cfg)
        logger.info("Empty transcript — fallback given.")
        return

    # Resolve an outstanding browser selection first.
    if pending_selection is not None:
        _handle_pending_selection(text)
        return

    direct = check_deterministic(text)

    if direct is not None:
        print(direct)
        speak(direct, cfg)
        logger.info(f"Deterministic bypass -> {direct}")
        return

    call = get_tool_call(text, cfg)

    if call is None:
        print(FALLBACK_MESSAGE)
        speak(FALLBACK_MESSAGE, cfg)
        logger.info("LLM returned no tool call — fallback given.")
        return

    tool_fn = TOOL_REGISTRY.get(call["name"])

    if tool_fn is None:
        print(f"[core] LLM called unknown tool: {call['name']}")
        print(FALLBACK_MESSAGE)
        speak(FALLBACK_MESSAGE, cfg)
        logger.warning(f"LLM called unknown tool: {call['name']}")
        return

    result = tool_fn(**call["arguments"])

    # Store any selection required by a named-tab request.
    if result.get("requires_selection"):
        pending_selection = {
            "selection_type": result["selection_type"],
            "matches": result["matches"],
            "target": call["arguments"]["target"],
        }

    print(result["message"])
    speak(result["message"], cfg)

    logger.info(
        f"Tool: {call['name']} | Args: {call['arguments']} | "
        f"Success: {result['success']} | Message: {result['message']}"
    )


def main():
    print(
        f"Assistant ready. Hold {cfg.hotkey.upper()} to talk, "
        "F9 to quit."
    )

    tray_thread = threading.Thread(
        target=run_tray,
        args=(cfg,),
        daemon=True,
    )
    tray_thread.start()

    start_bridge_in_background()
    start_browser_bridge_in_background()

    while True:
        try:
            handle_command()

        except KeyboardInterrupt:
            print("\nExiting.")
            break
