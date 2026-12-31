import json
from pathlib import Path
from datetime import datetime

DATABASE_FILE = Path("data/ip_threat_database.json")
REPORT_FILE = Path("reports/ip_threat_intelligence_report.txt")


def generate_report():

    print("\n====================================")
    print(" SENTINELAI - THREAT INTELLIGENCE REPORT")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("IP database not found!")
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

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as file:

            file.write("SENTINELAI - IP THREAT INTELLIGENCE REPORT\n")
            file.write("=" * 50 + "\n")
            file.write(f"Generated: {datetime.now().isoformat()}\n")
            file.write(f"Total IP Records: {len(records)}\n\n")

            for index, record in enumerate(records, start=1):

                file.write(f"IP RECORD {index}\n")
                file.write("-" * 30 + "\n")
                file.write(f"IP Address: {record.get('ip_address', 'Unknown')}\n")
                file.write(f"Threat Level: {record.get('threat_level', 'Unknown')}\n")
                file.write(f"Classification: {record.get('classification', 'Unknown')}\n")
                file.write(f"Last Updated: {record.get('last_updated', 'Unknown')}\n\n")

            file.write("=" * 50 + "\n")
            file.write("End of Report\n")

        print("\nThreat intelligence report generated!")
        print("Total records:", len(records))
        print("Saved at:", REPORT_FILE)

    except OSError as error:
        print("Unable to generate report:", error)


if __name__ == "__main__":
    generate_report()