
import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("logs/activity_events.json")


def save_activity(event_type, details, severity="INFO"):

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    event = {
        "timestamp": datetime.now().isoformat(),
        "event_type": event_type,
        "details": details,
        "severity": severity
    }

    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                events = json.load(file)

            if not isinstance(events, list):
                events = []

        except json.JSONDecodeError:
            events = []
    else:
        events = []

    events.append(event)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print("Activity event saved successfully!")


if __name__ == "__main__":

    save_activity(
        "SYSTEM_MONITOR",
        "System activity monitoring started",
        "INFO"
    )

    print("Log location:", LOG_FILE)
