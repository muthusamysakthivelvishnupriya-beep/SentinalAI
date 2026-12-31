
import json
from pathlib import Path
from collections import Counter

DATABASE_FILE = Path("data/ip_threat_database.json")
HISTORY_FILE = Path("data/threat_history.json")


def generate_analytics():

    print("\n====================================")
    print(" SENTINELAI - DATABASE ANALYTICS")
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

        history_count = 0

        if HISTORY_FILE.exists():
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if isinstance(history, list):
                history_count = len(history)

    except (json.JSONDecodeError, OSError) as error:
        print("Analytics error:", error)
        return

    records = [
        record for record in database
        if isinstance(record, dict)
    ]

    total_records = len(records)

    unique_ips = len({
        record.get("ip_address")
        for record in records
        if record.get("ip_address")
    })

    distribution = Counter(
        str(record.get("threat_level", "UNKNOWN")).upper()
        for record in records
    )

    most_common = (
        distribution.most_common(1)[0][0]
        if distribution else "NONE"
    )

    print("\nTotal Records:", total_records)
    print("Unique IP Addresses:", unique_ips)
    print("Threat History Records:", history_count)
    print("Most Common Threat Level:", most_common)

    print("\nThreat Distribution:")

    for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
        print(f"{level}: {distribution.get(level, 0)}")

    print("\nDatabase analytics generated successfully!")


if __name__ == "__main__":
    generate_analytics()
