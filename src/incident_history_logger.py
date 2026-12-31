
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "prioritized_incidents.json"
HISTORY_FILE = PROJECT_ROOT / "logs" / "incident_history.json"


def save_incident_history():

    print("\n======================================")
    print(" SENTINELAI - INCIDENT HISTORY LOGGER")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Prioritized incident file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            incidents = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read incidents:", error)
        return

    if not isinstance(incidents, list):
        print("Invalid incident file format!")
        return

    history = []

    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    entry = {
        "recorded_at": datetime.now().isoformat(
            timespec="seconds"
        ),
        "total_incidents": len(incidents),
        "incidents": incidents
    }

    history.append(entry)

    HISTORY_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print("\nIncident history saved successfully!")
    print("Incidents recorded:", len(incidents))
    print("Total history entries:", len(history))
    print("Saved at:", HISTORY_FILE)


if __name__ == "__main__":
    save_incident_history()
