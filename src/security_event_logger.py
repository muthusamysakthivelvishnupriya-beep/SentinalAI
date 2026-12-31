
import json
from pathlib import Path
from datetime import datetime

from login_anomaly_detector import detect_suspicious_logins

EVENT_FILE = Path("logs/security_event_history.json")


def save_security_events():

    print("\n====================================")
    print(" SENTINELAI SECURITY EVENT LOGGER")
    print("====================================")

    suspicious_events = detect_suspicious_logins()

    if not suspicious_events:
        print("\nNo suspicious events to record.")
        return

    EVENT_FILE.parent.mkdir(parents=True, exist_ok=True)

    records = []

    for event in suspicious_events:

        record = {
            "timestamp": datetime.now().isoformat(),
            "ip_address": event["ip_address"],
            "failed_attempts": event["failed_attempts"],
            "risk_level": event["risk_level"],
            "event_type": "Suspicious Login Activity"
        }

        records.append(record)

    try:
        existing_records = []

        if EVENT_FILE.exists():
            try:
                with open(EVENT_FILE, "r", encoding="utf-8") as file:
                    existing_records = json.load(file)

                if not isinstance(existing_records, list):
                    existing_records = []

            except json.JSONDecodeError:
                existing_records = []

        existing_records.extend(records)

        with open(EVENT_FILE, "w", encoding="utf-8") as file:
            json.dump(existing_records, file, indent=4)

        print("\nSecurity events saved successfully!")
        print("New records:", len(records))
        print("File:", EVENT_FILE)

    except OSError as error:
        print("Unable to save security events:", error)


if __name__ == "__main__":
    save_security_events()
