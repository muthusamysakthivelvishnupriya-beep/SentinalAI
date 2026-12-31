
import json
from pathlib import Path
from collections import Counter

EVENT_FILE = Path("logs/security_event_history.json")


def generate_monitoring_statistics():

    print("\n====================================")
    print(" SENTINELAI MONITORING STATISTICS")
    print("====================================")

    if not EVENT_FILE.exists():
        print("Security event history not found!")
        return

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read event history:", error)
        return

    if not isinstance(records, list):
        print("Invalid event history format!")
        return

    if not records:
        print("No security events available.")
        return

    severity_counts = Counter(
        record.get("risk_level", "UNKNOWN")
        for record in records
    )

    unique_ips = {
        record.get("ip_address", "Unknown")
        for record in records
    }

    print("\nTotal Security Events:", len(records))
    print("Unique IP Addresses:", len(unique_ips))

    print("\nRisk Distribution:")

    for severity, count in severity_counts.items():
        print(f"{severity}: {count}")

    print("\nAffected IP Addresses:")

    for ip in sorted(unique_ips):
        print("-", ip)

    print("\nStatistics generated successfully!")


if __name__ == "__main__":
    generate_monitoring_statistics()
