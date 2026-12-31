import csv
import json
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")
OUTPUT_FILE = Path("reports/ip_threat_report.csv")


def export_ip_threats():

    print("\n====================================")
    print(" SENTINELAI - IP THREAT CSV EXPORT")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("IP threat database not found!")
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

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    fields = [
        "ip_address",
        "threat_level",
        "classification",
        "last_updated"
    ]

    try:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for record in database:
                if isinstance(record, dict):
                    writer.writerow({
                        field: record.get(field, "")
                        for field in fields
                    })

        print("\nCSV export successful!")
        print("Total records:", len(database))
        print("Saved at:", OUTPUT_FILE)

    except OSError as error:
        print("Export failed:", error)


if __name__ == "__main__":
    export_ip_threats()