
import json
from pathlib import Path
from datetime import datetime

DATABASE_FILE = Path("data/ip_threat_database.json")
HISTORY_FILE = Path("data/threat_history.json")


def track_threat_history():

    print("\n====================================")
    print(" SENTINELAI - THREAT HISTORY TRACKER")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("Threat database not found!")
        return

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            database = json.load(file)

        if not isinstance(database, list):
            print("Invalid database format!")
            return

        history = []

        if HISTORY_FILE.exists():
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

    except (json.JSONDecodeError, OSError) as error:
        print("File error:", error)
        return

    ip_address = input("\nEnter IP address: ").strip()

    record = next(
        (
            item for item in database
            if isinstance(item, dict)
            and item.get("ip_address") == ip_address
        ),
        None
    )

    if record is None:
        print("IP address not found!")
        return

    history_record = {
        "ip_address": ip_address,
        "threat_level": record.get("threat_level", "UNKNOWN"),
        "classification": record.get("classification", "Unknown"),
        "recorded_at": datetime.now().isoformat()
    }

    history.append(history_record)

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)

        print("\nThreat history recorded successfully!")
        print("IP Address:", ip_address)
        print("Threat Level:", history_record["threat_level"])
        print("History File:", HISTORY_FILE)

    except OSError as error:
        print("Unable to save history:", error)


if __name__ == "__main__":
    track_threat_history()
