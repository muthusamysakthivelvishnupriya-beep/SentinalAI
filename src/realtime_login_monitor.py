
import json
import time
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("data/sample_logs.json")


def load_login_events():
    """Load login events from the project dataset."""

    if not LOG_FILE.exists():
        print("Login event file not found!")
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

        if not isinstance(events, list):
            print("Invalid login event format!")
            return []

        return events

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read login events:", error)
        return []


def monitor_login_activity():
    print("\n======================================")
    print(" SENTINELAI REAL-TIME LOGIN MONITOR")
    print("======================================")

    events = load_login_events()

    if not events:
        print("No login events available.")
        return

    for event in events:
        ip_address = event.get("ip_address", "Unknown")
        status = event.get("status", "Unknown")

        print("\nLogin Activity Detected")
        print("IP Address:", ip_address)
        print("Status:", status)
        print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        time.sleep(1)

    print("\nLogin monitoring completed.")
    print("Total events monitored:", len(events))


if __name__ == "__main__":
    monitor_login_activity()
