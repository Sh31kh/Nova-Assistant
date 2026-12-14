
import time

from browser_client import (
    browser_request,
    start_browser_bridge_in_background,
)


start_browser_bridge_in_background()

print("Waiting for both browser extensions...")

connected = set()
result = {"success": False}

for _ in range(30):
    result = browser_request("get_tabs", timeout=3)

    connected = {
        tab.get("browser")
        for tab in result.get("tabs", [])
    }

    if {"chrome", "opera"}.issubset(connected):
        break

    time.sleep(1)


if not {"chrome", "opera"}.issubset(connected):
    print("\nBoth browsers did not connect.")
    print("Connected browsers:", connected)
    print("Errors:", result.get("errors", []))

else:
    print("\nBoth browsers connected.")
    print("\nTesting GitHub tab matching...")

    result = browser_request(
        "find_tabs",
        {"target": "GitHub"},
        timeout=5
    )

    if result.get("success"):
        matches = result.get("tabs", [])

        print(f"\nFound {len(matches)} matching tab(s):")

        for tab in matches:
            print(
                f"[{tab['browser'].upper()}] "
                f"{tab['title']} | {tab['url']}"
            )

        if not matches:
            print("No matching tabs found.")

    else:
        print("\nMatching failed:", result.get("error"))
