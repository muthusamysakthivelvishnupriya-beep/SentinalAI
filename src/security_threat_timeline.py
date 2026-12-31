
import json
from pathlib import Path
from datetime import datetime

EVENT_FILE = Path("logs/security_event_history.json")


def generate_threat_timeline():

    print("\n====================================")
    print(" SENTINELAI SECURITY THREAT TIMELINE")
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

    if not isinstance(records, list) or not records:
        print("No security events available.")
        return

    valid_records = []

    for record in records:
        timestamp = record.get("timestamp")

        try:
            parsed_time = datetime.fromisoformat(timestamp)

            valid_records.append(
                (parsed_time, record)
            )

        except (ValueError, TypeError):
            continue

    valid_records.sort(key=lambda item: item[0])

    print("\nChronological Security Events:\n")

    for event_time, record in valid_records:

        print("----------------------------------")
        print("Time:", event_time.strftime("%Y-%m-%d %H:%M:%S"))
        print("IP Address:", record.get("ip_address", "Unknown"))
        print("Risk Level:", record.get("risk_level", "UNKNOWN"))
        print("Event:", record.get("event_type", "Unknown"))

    print("\nTotal timeline events:", len(valid_records))


if __name__ == "__main__":
    generate_threat_timeline()
