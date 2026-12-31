
import json
from pathlib import Path
from datetime import datetime

DATABASE_FILE = Path("data/ip_threat_database.json")


def load_database():

    if not DATABASE_FILE.exists():
        return []

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        print("Invalid database structure!")
        return []

    except (json.JSONDecodeError, OSError) as error:
        print("Database loading error:", error)
        return []


def manage_database():

    print("\n====================================")
    print(" SENTINELAI - ADVANCED DATABASE")
    print("====================================")

    records = load_database()

    valid_records = [
        record for record in records
        if isinstance(record, dict)
        and record.get("ip_address")
    ]

    unique_records = {}

    for record in valid_records:
        unique_records[record["ip_address"]] = record

    final_records = list(unique_records.values())

    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(final_records, file, indent=4)

        print("\nDatabase management successful!")
        print("Original records:", len(records))
        print("Valid unique IP records:", len(final_records))
        print("Database updated:", datetime.now().isoformat())
        print("Location:", DATABASE_FILE)

    except OSError as error:
        print("Database update failed:", error)


if __name__ == "__main__":
    manage_database()
