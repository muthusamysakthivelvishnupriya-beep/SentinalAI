
import json
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")


def classify_ip_risk():

    print("\n====================================")
    print(" SENTINELAI - ADVANCED IP CLASSIFIER")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("IP database not found!")
        return []

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            database = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Database error:", error)
        return []

    if not isinstance(database, list):
        print("Invalid database format!")
        return []

    classified_records = []

    for record in database:

        if not isinstance(record, dict):
            continue

        threat_level = str(
            record.get("threat_level", "LOW")
        ).upper()

        failed_attempts = record.get("failed_attempts", 0)

        try:
            failed_attempts = max(0, int(failed_attempts))
        except (ValueError, TypeError):
            failed_attempts = 0

        level_scores = {
            "CRITICAL": 90,
            "HIGH": 70,
            "MEDIUM": 40,
            "LOW": 15
        }

        base_score = level_scores.get(threat_level, 15)

        attempt_score = min(failed_attempts * 2, 10)

        risk_score = min(base_score + attempt_score, 100)

        if risk_score >= 85:
            risk_category = "CRITICAL"
        elif risk_score >= 65:
            risk_category = "HIGH"
        elif risk_score >= 35:
            risk_category = "MEDIUM"
        else:
            risk_category = "LOW"

        result = {
            "ip_address": record.get("ip_address", "Unknown"),
            "original_threat_level": threat_level,
            "failed_attempts": failed_attempts,
            "risk_score": risk_score,
            "risk_category": risk_category
        }

        classified_records.append(result)

        print("\nIP Address:", result["ip_address"])
        print("Risk Score:", risk_score)
        print("Risk Category:", risk_category)

    print("\n====================================")
    print("IP CLASSIFICATION COMPLETED")
    print("Total IP Records:", len(classified_records))
    print("====================================")

    return classified_records


if __name__ == "__main__":
    classify_ip_risk()
