
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "correlated_security_events.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def track_security_incidents():

    print("\n======================================")
    print(" SENTINELAI - INCIDENT TRACKER")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Correlated event file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read correlated events:", error)
        return

    if not isinstance(events, list):
        print("Invalid correlated event format!")
        return

    incidents = []

    for event in events:

        if not isinstance(event, dict):
            continue

        incident_id = f"INC-{len(incidents) + 1:04d}"

        risk_level = event.get(
            "highest_risk_level", "LOW"
        )

        incident = {
            "incident_id": incident_id,
            "correlation_id": event.get(
                "correlation_id", "Unknown"
            ),
            "ip_address": event.get(
                "ip_address", "Unknown"
            ),
            "risk_level": risk_level,
            "related_event_count": event.get(
                "total_related_events", 0
            ),
            "event_ids": event.get("event_ids", []),
            "incident_status": "OPEN",
            "assigned_team": "Security Operations Team",
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        incidents.append(incident)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(incidents, file, indent=4)

    print("\nINCIDENT TRACKING RESULTS")
    print("-" * 40)

    for incident in incidents:
        print("\nIncident ID:", incident["incident_id"])
        print("IP Address:", incident["ip_address"])
        print("Risk Level:", incident["risk_level"])
        print("Status:", incident["incident_status"])

    print("\nTotal incidents created:", len(incidents))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    track_security_incidents()
