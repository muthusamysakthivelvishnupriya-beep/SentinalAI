
import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ALERT_FILE = PROJECT_ROOT / "logs" / "automated_threat_alerts.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "high_risk_notifications.json"


def generate_high_risk_notifications():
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

        severity = str(alert.get("severity", "")).upper()

        if severity != "HIGH":
            continue

        notifications.append({
            "ip_address": alert.get("ip_address", "Unknown"),
            "threat_score": alert.get("threat_score", 0),
            "priority": "HIGH",
            "notification_message": (
                "High-risk security activity detected. "
                "Please investigate and monitor this IP."
            ),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "GENERATED"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(notifications, file, indent=4)

    print("High-risk notification generation completed.")
    print("High-risk notifications:", len(notifications))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_high_risk_notifications()
