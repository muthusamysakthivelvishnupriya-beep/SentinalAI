
import json
from pathlib import Path
from datetime import datetime

DATABASE_FILE = Path("data/ip_threat_database.json")


def add_threat_record():

    print("\n====================================")
    print(" SENTINELAI - ADD THREAT RECORD")
    print("====================================")

    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

    if DATABASE_FILE.exists():
        try:
            with open(DATABASE_FILE, "r", encoding="utf-8") as file:
                database = json.load(file)

            if not isinstance(database, list):
                print("Invalid database format!")
                return

        except (json.JSONDecodeError, OSError) as error:
            print("Database error:", error)
            return
    else:
        database = []

    ip_address = input("\nEnter IP address: ").strip()

    if not ip_address:
        print("IP address cannot be empty!")
        return

    for record in database:
        if isinstance(record, dict) and record.get("ip_address") == ip_address:
            print("This IP address already exists!")
            return

    print("\nSelect Threat Level:")
    print("1. CRITICAL")
    print("2. HIGH")
    print("3. MEDIUM")
    print("4. LOW")

    choices = {
        "1": "CRITICAL",
        "2": "HIGH",
        "3": "MEDIUM",
        "4": "LOW"
    }

    choice = input("\nEnter choice: ").strip()

    if choice not in choices:
        print("Invalid threat level!")
        return

    new_record = {
        "ip_address": ip_address,
        "threat_level": choices[choice],
        "classification": "Manually Added Record",
        "last_updated": datetime.now().isoformat(),
        "source": "Manual Entry"
    }

    database.append(new_record)

    try:
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(database, file, indent=4)

        print("\nThreat record added successfully!")
        print("IP Address:", ip_address)
        print("Threat Level:", choices[choice])

    except OSError as error:
        print("Unable to save record:", error)


if __name__ == "__main__":
    add_threat_record()
