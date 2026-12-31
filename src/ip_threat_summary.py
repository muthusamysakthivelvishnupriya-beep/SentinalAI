import json
from pathlib import Path
from collections import Counter

DATABASE_FILE = Path("data/ip_threat_database.json")


def generate_ip_threat_summary():

    print("\n====================================")
    print(" SENTINELAI - IP THREAT SUMMARY")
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

    threat_counts = Counter(
        record.get("threat_level", "UNKNOWN")
        for record in database
        if isinstance(record, dict)
    )

    print("\nTotal IP Records:", len(database))
    print("\nThreat Distribution:")

    for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
        print(f"{level}: {threat_counts.get(level, 0)}")

    print("\nIP Threat Summary Generated Successfully!")


if __name__ == "__main__":
    generate_ip_threat_summary()