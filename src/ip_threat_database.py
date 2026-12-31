
import json
from pathlib import Path
from datetime import datetime

from ip_threat_classifier import classify_ip_threats

DATABASE_FILE = Path("data/ip_threat_database.json")


def save_ip_threat_database():

    print("\n====================================")
    print(" SENTINELAI IP THREAT DATABASE")
    print("====================================")

    classified_ips = classify_ip_threats()

    if not classified_ips:
        print("\nNo IP information available.")
        return []

    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        existing_records = []

        if DATABASE_FILE.exists():
            try:
                with open(DATABASE_FILE, "r", encoding="utf-8") as file:
                    existing_records = json.load(file)

                if not isinstance(existing_records, list):
                    existing_records = []

            except json.JSONDecodeError:
                existing_records = []

        # Update existing IP records instead of duplicating them
        database = {
            record["ip_address"]: record
            for record in existing_records
            if isinstance(record, dict) and "ip_address" in record
        }

        for item in classified_ips:
            database[item["ip_address"]] = {
                **item,
                "last_updated": datetime.now().isoformat()
            }

        final_records = list(database.values())

        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(final_records, file, indent=4)

        print("\nIP threat database updated successfully!")
        print("Total IP records:", len(final_records))
        print("Database location:", DATABASE_FILE)

        return final_records

    except OSError as error:
        print("Unable to save database:", error)
        return []


if __name__ == "__main__":
    save_ip_threat_database()
