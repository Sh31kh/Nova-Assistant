import time

from browser_client import (
    start_browser_bridge_in_background,
    browser_request
)

start_browser_bridge_in_background()

print("Waiting for browser extensions...")

result = {"success": False}

for _ in range(20):
    result = browser_request("get_tabs", timeout=2)

    if result.get("success"):
        break

    time.sleep(0.5)

if result.get("success"):
    print("\nConnected! Open tabs:")

    for tab in result["tabs"]:
        print(
            f"[{tab['browser'].upper()}] "
            f"ID: {tab['id']} | {tab['title']} | {tab['url']}"
        )
else:
    print("\nFailed:", result.get("error"))
