
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.notification_config import NOTIFICATION_SETTINGS

ALERT_FILE = PROJECT_ROOT / "logs" / "advanced_login_alerts.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "prioritized_notifications.json"

PRIORITY_MAP = {
    "CRITICAL": {
        "priority": 1,
        "action": "IMMEDIATE INVESTIGATION"
    },
    "HIGH": {
        "priority": 2,
        "action": "URGENT REVIEW"
    },
    "MEDIUM": {
        "priority": 3,
        "action": "SCHEDULED REVIEW"
    },
    "LOW": {
        "priority": 4,
        "action": "ROUTINE MONITORING"
    }
}


def manage_notification_priority():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION PRIORITY")
    print("======================================")

    if not NOTIFICATION_SETTINGS["notifications_enabled"]:
        print("Notifications are disabled!")
        return

    if not ALERT_FILE.exists():
        print("Alert file not found!")
        return

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alerts:", error)
        return

    if not isinstance(alerts, list):
        print("Invalid alert file format!")
        return

    prioritized = []

    for alert in alerts:

        if not isinstance(alert, dict):
            continue

        risk_level = str(
            alert.get("risk_level", "")
        ).upper()

        if risk_level not in PRIORITY_MAP:
            continue

        details = PRIORITY_MAP[risk_level]

        prioritized.append({
            "ip_address": alert.get("ip_address", "Unknown"),
            "risk_level": risk_level,
            "risk_score": alert.get("risk_score", 0),
            "priority_number": details["priority"],
            "recommended_action": details["action"],
            "message": alert.get("message", "Security alert")
        })

    prioritized.sort(
        key=lambda item: item["priority_number"]
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(prioritized, file, indent=4)

    print("\nPRIORITIZED NOTIFICATIONS")
    print("-" * 40)

    for item in prioritized:

        print("\nIP Address:", item["ip_address"])
        print("Risk Level:", item["risk_level"])
        print("Priority:", item["priority_number"])
        print("Action:", item["recommended_action"])

    print("\nTotal prioritized notifications:", len(prioritized))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    manage_notification_priority()
