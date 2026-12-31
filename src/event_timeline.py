
import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("data/sample_logs.json")


def display_timeline():

    if not LOG_FILE.exists():
        print("Sample log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        events = json.load(file)

    events.sort(
        key=lambda event: datetime.strptime(
            event["timestamp"], "%Y-%m-%d %H:%M:%S"
        )
    )

    print("=" * 55)
    print("       SENTINELAI SECURITY EVENT TIMELINE")
    print("=" * 55)

    for event in events:
        print(
            f"{event['timestamp']} | "
            f"{event['ip_address']} | "
            f"{event['username']} | "
            f"{event['status']}"
        )

    print("=" * 55)
    print("Total Events:", len(events))


if __name__ == "__main__":
    display_timeline()
