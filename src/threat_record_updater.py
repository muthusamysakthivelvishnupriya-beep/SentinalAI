
import json
from pathlib import Path
from datetime import datetime

DATABASE_FILE = Path("data/ip_threat_database.json")


def update_threat_record():

    print("\n====================================")
    print(" SENTINELAI - THREAT RECORD UPDATER")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("Database not found!")
        return

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            database = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Database error:", error)
        return

    if not isinstance(database, list):
        print("Invalid database format!")
        return

    search_ip = input("\nEnter IP address to update: ").strip()

    target = next(
        (
            record for record in database
            if isinstance(record, dict)
            and record.get("ip_address") == search_ip
        ),
        None
    )

    if target is None:
        print("IP address not found!")
        return

    print("\nCurrent Threat Level:", target.get("threat_level", "Unknown"))

    print("\nSelect New Threat Level:")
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
        print("Invalid choice!")
        return

    target["threat_level"] = choices[choice]
    target["classification"] = "Manually Updated Record"
    target["last_updated"] = datetime.now().isoformat()

    try:
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(database, file, indent=4)

        print("\nThreat record updated successfully!")
        print("IP Address:", search_ip)
        print("New Threat Level:", choices[choice])

    except OSError as error:
        print("Unable to update database:", error)


if __name__ == "__main__":
    update_threat_record()
