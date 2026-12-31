
import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.notification_config import NOTIFICATION_SETTINGS

ALERT_FILE = PROJECT_ROOT / "logs" / "advanced_login_alerts.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "critical_threat_notifications.json"


def handle_critical_threats():

    print("\n======================================")
    print(" SENTINELAI - CRITICAL THREAT HANDLER")
    print("======================================")

    if not NOTIFICATION_SETTINGS["notifications_enabled"]:
        print("Notifications are disabled!")
        return

    if not ALERT_FILE.exists():
        print("Threat alert file not found!")
        return

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alerts:", error)
        return

    if not isinstance(alerts, list):
        print("Invalid alert format!")
        return

    critical_notifications = []

    for alert in alerts:

        if not isinstance(alert, dict):
            continue

        if str(alert.get("risk_level", "")).upper() == "CRITICAL":

            notification = {
                "ip_address": alert.get("ip_address", "Unknown"),
                "risk_score": alert.get("risk_score", 0),
                "risk_level": "CRITICAL",
                "priority": "IMMEDIATE",
                "message": "Critical security activity detected. Immediate investigation recommended.",
                "timestamp": datetime.now().isoformat(),
                "status": "GENERATED"
            }

            critical_notifications.append(notification)

            print("\nCRITICAL THREAT DETECTED!")
            print("IP Address:", notification["ip_address"])
            print("Risk Score:", notification["risk_score"])
            print("Priority:", notification["priority"])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(critical_notifications, file, indent=4)

    print("\nTotal critical notifications:", len(critical_notifications))
    print("Saved at:", OUTPUT_FILE)
    print("\nCritical threat handling completed!")


if __name__ == "__main__":
    handle_critical_threats()
