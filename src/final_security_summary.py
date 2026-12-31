import json
from pathlib import Path
from collections import Counter
from datetime import datetime

LOG_FILE = Path("data/sample_logs.json")
ALERT_FILE = Path("logs/security_alerts.json")


def load_json(file_path):
    if not file_path.exists():
        print(f"File not found: {file_path}")
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print(f"Invalid JSON file: {file_path}")
        return []


def generate_summary():
    logs = load_json(LOG_FILE)
    alerts = load_json(ALERT_FILE)

    if not logs:
        print("No security log data available.")
        return

    successful = sum(
        1 for event in logs
        if event.get("status") == "SUCCESS"
    )

    failed = sum(
        1 for event in logs
        if event.get("status") == "FAILED"
    )

    ip_activity = Counter(
        event.get("ip_address", "Unknown")
        for event in logs
    )

    print("=" * 55)
    print("       SENTINELAI FINAL SECURITY SUMMARY")
    print("=" * 55)
    print("Generated At:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-" * 55)
    print("Total Events       :", len(logs))
    print("Successful Logins  :", successful)
    print("Failed Logins      :", failed)
    print("Unique IP Addresses:", len(ip_activity))
    print("Generated Alerts   :", len(alerts))
    print("-" * 55)

    print("IP Activity:")
    for ip, count in ip_activity.items():
        print(f"  {ip}: {count} events")

    print("-" * 55)
    print("Security Alerts:")

    if alerts:
        for alert in alerts:
            print("  IP Address:", alert.get("ip_address"))
            print("  Severity:", alert.get("severity"))
            print("  Failed Attempts:", alert.get("failed_attempts"))
    else:
        print("  No alerts found.")

    print("=" * 55)


if __name__ == "__main__":
    generate_summary()