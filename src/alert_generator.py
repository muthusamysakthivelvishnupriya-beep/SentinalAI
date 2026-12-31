
import json
from pathlib import Path
from datetime import datetime
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")
ALERT_FILE = Path("logs/security_alerts.json")

MAX_FAILED_ATTEMPTS = 3


def classify_risk(attempts):

    if attempts >= 10:
        return "CRITICAL"
    elif attempts >= 5:
        return "HIGH"
    elif attempts >= 3:
        return "MEDIUM"
    elif attempts >= 1:
        return "LOW"
    else:
        return "SAFE"


def generate_alerts():

    if not LOG_FILE.exists():
        print("Security log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    failed_attempts = Counter()

    for event in logs:

        if event.get("status", "").upper() == "FAILED":
            ip = event.get("ip_address", "Unknown")
            failed_attempts[ip] += 1

    alerts = []

    for ip, count in failed_attempts.items():

        if count >= MAX_FAILED_ATTEMPTS:

            severity = classify_risk(count)

            alert = {
                "timestamp": datetime.now().isoformat(),
                "ip_address": ip,
                "failed_attempts": count,
                "severity": severity,
                "message": "Repeated failed login detected"
            }

            alerts.append(alert)

    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(ALERT_FILE, "w", encoding="utf-8") as file:
        json.dump(alerts, file, indent=4)

    print("=" * 45)
    print("       SENTINELAI ALERT GENERATOR")
    print("=" * 45)

    print("Alerts Generated:", len(alerts))

    for alert in alerts:
        print("\nIP Address:", alert["ip_address"])
        print("Failed Attempts:", alert["failed_attempts"])
        print("Risk Level:", alert["severity"])

    print("=" * 45)


if __name__ == "__main__":
    generate_alerts()
