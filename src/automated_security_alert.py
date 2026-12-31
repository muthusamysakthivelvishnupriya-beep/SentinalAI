
import json
from pathlib import Path
from datetime import datetime

from login_anomaly_detector import detect_suspicious_logins

ALERT_FILE = Path("logs/realtime_security_alerts.json")


def generate_security_alerts():

    print("\n====================================")
    print(" SENTINELAI AUTOMATED ALERT SYSTEM")
    print("====================================")

    suspicious_events = detect_suspicious_logins()

    if not suspicious_events:
        print("\nNo alerts generated.")
        return []

    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)

    alerts = []

    for event in suspicious_events:

        if event["risk_level"] in ("HIGH", "MEDIUM"):

            alert = {
                "timestamp": datetime.now().isoformat(),
                "ip_address": event["ip_address"],
                "failed_attempts": event["failed_attempts"],
                "severity": event["risk_level"],
                "message": "Repeated failed login activity detected"
            }

            alerts.append(alert)

            print("\nSECURITY ALERT GENERATED!")
            print("IP:", alert["ip_address"])
            print("Severity:", alert["severity"])

    try:
        existing_alerts = []

        if ALERT_FILE.exists():
            try:
                with open(ALERT_FILE, "r", encoding="utf-8") as file:
                    existing_alerts = json.load(file)

                if not isinstance(existing_alerts, list):
                    existing_alerts = []

            except json.JSONDecodeError:
                existing_alerts = []

        existing_alerts.extend(alerts)

        with open(ALERT_FILE, "w", encoding="utf-8") as file:
            json.dump(existing_alerts, file, indent=4)

        print("\nTotal new alerts:", len(alerts))
        print("Alert file:", ALERT_FILE)

    except OSError as error:
        print("Unable to save alerts:", error)

    return alerts


if __name__ == "__main__":
    generate_security_alerts()
