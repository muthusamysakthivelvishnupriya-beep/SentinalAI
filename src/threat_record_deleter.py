
import json
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")


def delete_threat_record():

    print("\n====================================")
    print(" SENTINELAI - THREAT RECORD DELETER")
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

    search_ip = input("\nEnter IP address to delete: ").strip()

    matching = [
        record for record in database
        if isinstance(record, dict)
        and record.get("ip_address") == search_ip
    ]

    if not matching:
        print("IP address not found!")
        return

    print("\nRecord found:", search_ip)

    confirmation = input("Confirm deletion? (yes/no): ").strip().lower()

    if confirmation != "yes":
        print("Deletion cancelled.")
        return

    updated_database = [
        record for record in database
        if not (
            isinstance(record, dict)
            and record.get("ip_address") == search_ip
        )
    ]

    try:
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(updated_database, file, indent=4)

        print("\nThreat record deleted successfully!")
        print("Deleted IP:", search_ip)

    except OSError as error:
        print("Unable to update database:", error)


if __name__ == "__main__":
    delete_threat_record()
