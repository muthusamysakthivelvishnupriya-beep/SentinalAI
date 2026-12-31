
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

STATUS_FILE = PROJECT_ROOT / "logs" / "notification_status.json"
SUMMARY_FILE = PROJECT_ROOT / "logs" / "notification_summary.json"


def generate_notification_summary():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION SUMMARY")
    print("======================================")

    if not STATUS_FILE.exists():
        print("Notification status file not found!")
        return

    try:
        with open(STATUS_FILE, "r", encoding="utf-8") as file:
            notifications = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read notification status:", error)
        return

    if not isinstance(notifications, list):
        print("Invalid notification status format!")
        return

    risk_counts = Counter()
    status_counts = Counter()

    for item in notifications:

        if not isinstance(item, dict):
            continue

        risk_counts[item.get("risk_level", "UNKNOWN")] += 1
        status_counts[item.get("status", "UNKNOWN")] += 1

    summary = {
        "total_notifications": len(notifications),
        "risk_level_distribution": dict(risk_counts),
        "status_distribution": dict(status_counts)
    }

    SUMMARY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nTOTAL NOTIFICATIONS:", summary["total_notifications"])

    print("\nRISK LEVEL DISTRIBUTION:")
    for level, count in risk_counts.items():
        print(f"{level}: {count}")

    print("\nSTATUS DISTRIBUTION:")
    for status, count in status_counts.items():
        print(f"{status}: {count}")

    print("\nSummary saved:", SUMMARY_FILE)


if __name__ == "__main__":
    generate_notification_summary()
