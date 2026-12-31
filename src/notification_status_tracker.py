
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

HISTORY_FILE = PROJECT_ROOT / "logs" / "notification_history.json"
STATUS_FILE = PROJECT_ROOT / "logs" / "notification_status.json"


def track_notification_status():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION STATUS")
    print("======================================")

    if not HISTORY_FILE.exists():
        print("Notification history file not found!")
        return

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read notification history:", error)
        return

    if not isinstance(history, list):
        print("Invalid notification history format!")
        return

    statuses = []

    for entry in history:

        if not isinstance(entry, dict):
            continue

        notifications = entry.get("notifications", [])

        if not isinstance(notifications, list):
            continue

        for notification in notifications:

            if not isinstance(notification, dict):
                continue

            statuses.append({
                "ip_address": notification.get("ip_address", "Unknown"),
                "risk_level": notification.get("risk_level", "UNKNOWN"),
                "risk_score": notification.get("risk_score", 0),
                "message": notification.get("message", "Security alert"),
                "status": "PENDING_REVIEW",
                "notification_time": entry.get("recorded_at", "Unknown")
            })

    STATUS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(STATUS_FILE, "w", encoding="utf-8") as file:
        json.dump(statuses, file, indent=4)

    print("\nNOTIFICATION STATUS SUMMARY")
    print("-" * 35)
    print("Total notifications:", len(statuses))
    print("Pending review:", len(statuses))
    print("Reviewed: 0")
    print("Resolved: 0")
    print("\nStatus file saved:", STATUS_FILE)


if __name__ == "__main__":
    track_notification_status()
