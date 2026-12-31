
from pathlib import Path
from datetime import datetime

from ip_threat_scoring_engine import calculate_threat_score
from threat_priority_classifier import classify_threat_priority

OUTPUT_FILE = Path("reports/threat_scoring_report.txt")


def generate_threat_scoring_report():

    records = calculate_threat_score()

    if not records:
        print("No threat records available!")
        return

    priorities = classify_threat_priority()

    priority_map = {
        record.get("ip_address"): record.get("priority", "UNKNOWN")
        for record in priorities
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        file.write("SENTINELAI - THREAT SCORING REPORT\n")
        file.write("=" * 45 + "\n")
        file.write(f"Generated: {datetime.now()}\n\n")

        file.write(f"Total IP Records: {len(records)}\n\n")

        for record in records:

            ip = record.get("ip_address", "Unknown")
            score = record.get("risk_score", 0)
            category = record.get("risk_category", "Unknown")
            priority = priority_map.get(ip, "UNKNOWN")

            file.write(f"IP Address: {ip}\n")
            file.write(f"Threat Score: {score}\n")
            file.write(f"Risk Category: {category}\n")
            file.write(f"Priority: {priority}\n")
            file.write("-" * 35 + "\n")

    print("Threat scoring report generated successfully!")
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_threat_scoring_report()
