import json
from pathlib import Path
from collections import Counter

DATABASE_FILE = Path("data/ip_threat_database.json")


def generate_statistics():

    print("\n====================================")
    print(" SENTINELAI - IP THREAT STATISTICS")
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

    records = [r for r in database if isinstance(r, dict)]

    total = len(records)

    levels = Counter(
        record.get("threat_level", "UNKNOWN")
        for record in records
    )

    high_risk = levels.get("HIGH", 0) + levels.get("CRITICAL", 0)

    highest = next(
        (level for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
         if levels.get(level, 0) > 0),
        "NONE"
    )

    percentage = (high_risk / total * 100) if total else 0

    print("\nTotal IP Records:", total)
    print("Highest Threat Category:", highest)
    print("High/Critical IP Records:", high_risk)
    print(f"High/Critical Percentage: {percentage:.2f}%")

    print("\nThreat Level Distribution:")

    for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
        print(f"{level}: {levels.get(level, 0)}")

    print("\nStatistics generated successfully!")


if __name__ == "__main__":
    generate_statistics()