import time

from browser_client import (
    browser_request,
    start_browser_bridge_in_background,
)

start_browser_bridge_in_background()

print("Waiting for browser extensions...")

connected = set()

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
    print("Both browsers did not connect.")
    raise SystemExit(1)

print("\nBoth browsers connected.")

result = browser_request(
    "find_tabs",
    {"target": "GitHub"},
    timeout=5
)

matches = result.get("tabs", [])

if len(matches) != 1:
    print(f"Expected exactly one GitHub tab, found {len(matches)}.")
    raise SystemExit(1)

tab = matches[0]

print("\nFound tab:")
print(f"Browser: {tab['browser']}")
print(f"Title: {tab['title']}")
print(f"Tab ID: {tab['id']}")

confirmation = input("\nClose this tab? (y/n): ")

if confirmation.lower() == "y":
    result = browser_request(
        "close_tab",
        {
            "browser": tab["browser"],
            "tab_id": tab["id"]
        },
        timeout=5
    )

    print("\nResult:", result)
else:
    print("\nCancelled. Nothing was closed.")
