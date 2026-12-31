
import json
import sys
from pathlib import Path
from datetime import datetime

# Add SentinelAI project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.notification_config import NOTIFICATION_SETTINGS

ALERT_FILE = PROJECT_ROOT / "logs" / "advanced_login_alerts.json"


def generate_threat_notifications():

    print("\n======================================")
    print(" SENTINELAI - THREAT NOTIFICATION ENGINE")
    print("======================================")

    if not NOTIFICATION_SETTINGS["notifications_enabled"]:
        print("Notifications are disabled!")
        return []

    if not ALERT_FILE.exists():
        print("Threat alert file not found!")
        return []

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alerts:", error)
        return []

    if not isinstance(alerts, list):
        print("Invalid alert file format!")
        return []

    allowed_levels = NOTIFICATION_SETTINGS["supported_levels"]
    minimum_level = NOTIFICATION_SETTINGS["minimum_alert_level"]

    level_order = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
        "CRITICAL": 4
    }

    if minimum_level not in level_order:
        print("Invalid minimum alert level!")
        return []

    notifications = []

    for alert in alerts:

        if not isinstance(alert, dict):
            continue

        risk_level = str(
            alert.get("risk_level", "")
        ).upper()

        if risk_level not in allowed_levels:
            continue

        if level_order[risk_level] < level_order[minimum_level]:
            continue

        notification = {
            "ip_address": alert.get("ip_address", "Unknown"),
            "risk_level": risk_level,
            "risk_score": alert.get("risk_score", 0),
            "message": alert.get(
                "message",
                "Suspicious activity detected"
            ),
            "notification_time": datetime.now().isoformat(),
            "status": "GENERATED"
        }

        notifications.append(notification)

        if NOTIFICATION_SETTINGS["console_notifications_enabled"]:

            print("\nTHREAT NOTIFICATION")
            print("------------------------------")
            print("IP Address:", notification["ip_address"])
            print("Risk Level:", risk_level)
            print("Risk Score:", notification["risk_score"])
            print("Message:", notification["message"])

    print("\nTotal notifications generated:", len(notifications))

    return notifications


if __name__ == "__main__":
    generate_threat_notifications()
