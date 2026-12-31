
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

HISTORY_FILE = PROJECT_ROOT / "logs" / "advanced_notification_history.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "prioritized_security_alerts.json"


def prioritize_alerts():
    if not HISTORY_FILE.exists():
        print("Notification history file not found:", HISTORY_FILE)
        return

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            notifications = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read notification history:", error)
        return

    if not isinstance(notifications, list):
        print("Invalid notification history format.")
        return

    priority_order = {
        "URGENT": 1,
        "HIGH": 2,
        "MEDIUM": 3,
        "LOW": 4
    }

    prioritized = sorted(
        [item for item in notifications if isinstance(item, dict)],
        key=lambda item: priority_order.get(
            str(item.get("priority", "LOW")).upper(), 5
        )
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(prioritized, file, indent=4)

    print("Alert prioritization completed.")
    print("Total alerts:", len(prioritized))

    for item in prioritized:
        print(
            item.get("priority", "UNKNOWN"),
            "-",
            item.get("ip_address", "Unknown")
        )

    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    prioritize_alerts()
