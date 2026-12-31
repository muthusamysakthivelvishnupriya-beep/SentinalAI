
import json
from pathlib import Path

ALERT_FILE = Path("logs/security_alerts.json")


def get_priority(severity):

    priority_map = {
        "CRITICAL": 1,
        "HIGH": 2,
        "MEDIUM": 3,
        "LOW": 4,
        "SAFE": 5
    }

    return priority_map.get(severity.upper(), 6)


def prioritize_alerts():

    if not ALERT_FILE.exists():
        print("Alert file not found!")
        return

    with open(ALERT_FILE, "r", encoding="utf-8") as file:
        alerts = json.load(file)

    alerts.sort(
        key=lambda alert: get_priority(
            alert.get("severity", "UNKNOWN")
        )
    )

    print("=" * 50)
    print("       SENTINELAI ALERT PRIORITY SYSTEM")
    print("=" * 50)

    if not alerts:
        print("No alerts available.")

    for index, alert in enumerate(alerts, start=1):

        print(f"\nPriority Position: {index}")
        print("IP Address:", alert.get("ip_address"))
        print("Severity:", alert.get("severity"))
        print("Failed Attempts:", alert.get("failed_attempts"))

    print("\n" + "=" * 50)


if __name__ == "__main__":
    prioritize_alerts()
