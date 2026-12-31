
import json
from pathlib import Path

ALERT_FILE = Path("logs/security_alerts.json")

REQUIRED_FIELDS = [
    "ip_address",
    "failed_attempts",
    "severity",
    "message",
    "timestamp"
]

VALID_SEVERITIES = [
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "SAFE"
]


def validate_alerts():

    if not ALERT_FILE.exists():
        print("Alert file not found!")
        return

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)
    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return

    if not isinstance(alerts, list):
        print("Invalid alert format!")
        return

    print("=" * 45)
    print("     SENTINELAI ALERT VALIDATION")
    print("=" * 45)

    valid_count = 0

    for index, alert in enumerate(alerts, start=1):

        if not isinstance(alert, dict):
            print(f"Alert {index}: INVALID")
            continue

        missing = [
            field for field in REQUIRED_FIELDS
            if field not in alert or alert[field] is None
        ]

        severity = str(alert.get("severity", "")).upper()

        if not missing and severity in VALID_SEVERITIES:
            print(f"Alert {index}: VALID")
            valid_count += 1
        else:
            print(f"Alert {index}: INVALID")
            if missing:
                print("Missing fields:", missing)
            if severity not in VALID_SEVERITIES:
                print("Invalid severity:", severity)

    print("-" * 45)
    print("Total Alerts:", len(alerts))
    print("Valid Alerts:", valid_count)
    print("Invalid Alerts:", len(alerts) - valid_count)
    print("=" * 45)


if __name__ == "__main__":
    validate_alerts()
