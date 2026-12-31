
import json
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")


def filter_threat_records():

    print("\n====================================")
    print(" SENTINELAI - THREAT FILTER")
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
        print("Invalid choice!")
        return

    selected_level = choices[choice]

    filtered_records = [
        record for record in database
        if isinstance(record, dict)
        and str(record.get("threat_level", "")).upper() == selected_level
    ]

    print(f"\n{selected_level} THREAT RECORDS")
    print("-" * 35)

    if not filtered_records:
        print("No records found for this threat level.")
        return

    for record in filtered_records:
        print("IP Address:", record.get("ip_address", "Unknown"))
        print("Classification:", record.get("classification", "Unknown"))
        print("Last Updated:", record.get("last_updated", "Unknown"))
        print("-" * 35)

    print("Total matching records:", len(filtered_records))


if __name__ == "__main__":
    filter_threat_records()
