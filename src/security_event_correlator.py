
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "classified_security_events.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "correlated_security_events.json"


def correlate_security_events():

    print("\n======================================")
    print(" SENTINELAI - EVENT CORRELATION")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Classified event file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read events:", error)
        return

    if not isinstance(events, list):
        print("Invalid event file format!")
        return

    grouped_events = defaultdict(list)

    for event in events:

        if not isinstance(event, dict):
            continue

        ip_address = event.get("ip_address", "Unknown")
        grouped_events[ip_address].append(event)

    correlated = []

    for ip_address, records in grouped_events.items():

        levels = [
            str(record.get("risk_level", "LOW")).upper()
            for record in records
        ]

        if "CRITICAL" in levels:
            highest_level = "CRITICAL"
        elif "HIGH" in levels:
            highest_level = "HIGH"
        elif "MEDIUM" in levels:
            highest_level = "MEDIUM"
        else:
            highest_level = "LOW"

        correlated.append({
            "correlation_id": f"COR-{len(correlated) + 1:04d}",
            "ip_address": ip_address,
            "total_related_events": len(records),
            "highest_risk_level": highest_level,
            "event_ids": [
                record.get("event_id", "Unknown")
                for record in records
            ],
            "correlation_time": datetime.now().isoformat(
                timespec="seconds"
            ),
            "requires_investigation": (
                highest_level in ["HIGH", "CRITICAL"]
                or len(records) >= 3
            )
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(correlated, file, indent=4)

    print("\nCORRELATION RESULTS")
    print("-" * 40)

    for item in correlated:
        print("\nIP Address:", item["ip_address"])
        print("Related Events:", item["total_related_events"])
        print("Highest Risk:", item["highest_risk_level"])
        print("Investigation Required:", item["requires_investigation"])

    print("\nTotal correlated groups:", len(correlated))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    correlate_security_events()
