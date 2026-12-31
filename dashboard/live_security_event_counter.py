import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def load_events():
    if not LOG_FILE.exists():
        print("Security log file not found.")
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("incidents", [])

        return []

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error loading events: {error}")
        return []


def count_security_events():
    events = load_events()

    valid_events = [
        event for event in events
        if isinstance(event, dict)
    ]

    severity_counts = Counter(
        str(event.get("severity", "UNKNOWN")).upper()
        for event in valid_events
    )

    print("\n===== LIVE SECURITY EVENT COUNTER =====")
    print(f"Total Security Events: {len(valid_events)}")

    print("\nSeverity Statistics:")

    for severity, count in severity_counts.items():
        print(f"{severity}: {count}")

    print("\nEvent counter completed.")


if __name__ == "__main__":
    count_security_events()