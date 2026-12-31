import json
from pathlib import Path
from collections import Counter
import matplotlib.pyplot as plt

DATABASE_FILE = Path("data/ip_threat_database.json")
OUTPUT_FILE = Path("reports/ip_threat_distribution.png")


def create_ip_threat_chart():

    print("\n====================================")
    print(" SENTINELAI - IP THREAT VISUALIZER")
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

    levels = Counter(
        record.get("threat_level", "UNKNOWN")
        for record in records
    )

    labels = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    values = [levels.get(level, 0) for level in labels]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 6))
    plt.bar(labels, values)
    plt.title("SentinelAI - IP Threat Distribution")
    plt.xlabel("Threat Level")
    plt.ylabel("Number of IP Records")
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig(OUTPUT_FILE, dpi=150)
    plt.close()

    print("\nThreat visualization generated!")
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    create_ip_threat_chart()