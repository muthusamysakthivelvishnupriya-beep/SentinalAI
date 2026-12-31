
import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ALERT_FILE = PROJECT_ROOT / "logs" / "automated_threat_alerts.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "critical_threat_notifications.json"


def generate_critical_notifications():
    if not ALERT_FILE.exists():
        print("Threat alert file not found:", ALERT_FILE)
        return

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alert file:", error)
        return

    if isinstance(alerts, dict):
        alerts = alerts.get("alerts", [])

    if not isinstance(alerts, list):
        print("Invalid alert data format.")
        return

    notifications = []

    for alert in alerts:
        if not isinstance(alert, dict):
            continue

        if str(alert.get("severity", "")).upper() != "CRITICAL":
            continue

        notifications.append({
            "ip_address": alert.get("ip_address", "Unknown"),
            "threat_score": alert.get("threat_score", 0),
            "priority": "URGENT",
            "notification_message": (
                "CRITICAL security threat detected. "
                "Immediate investigation recommended."
            ),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "GENERATED"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(notifications, file, indent=4)

    print("Critical threat notification generation completed.")
    print("Critical notifications:", len(notifications))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_critical_notifications()
