import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def load_incidents():
    if not INCIDENT_FILE.exists():
        print("Security incident file not found.")
        return []

    try:
        with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("incidents", [])

        return []

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error reading incidents: {error}")
        return []


def calculate_event_frequency():
    incidents = load_incidents()

    if not incidents:
        print("No security events available.")
        return

    event_types = Counter()

    for incident in incidents:
        if isinstance(incident, dict):
            event_type = incident.get(
                "event_type",
                incident.get("type", "Unknown")
            )
            event_types[str(event_type)] += 1

    print("\n===== SECURITY EVENT FREQUENCY =====")
    print(f"Total Events: {sum(event_types.values())}")

    for event_type, count in event_types.most_common():
        print(f"{event_type}: {count}")


if __name__ == "__main__":
    calculate_event_frequency()