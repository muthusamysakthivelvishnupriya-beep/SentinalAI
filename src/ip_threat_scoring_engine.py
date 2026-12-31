
import json
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")

THREAT_SCORES = {
    "CRITICAL": 70,
    "HIGH": 50,
    "MEDIUM": 30,
    "LOW": 10
}


def calculate_threat_score():

    print("\n====================================")
    print(" SENTINELAI - THREAT SCORING ENGINE")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("Database not found!")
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

    results = []

    for record in database:

        if not isinstance(record, dict):
            continue

        ip_address = record.get("ip_address", "Unknown")
        threat_level = str(
            record.get("threat_level", "LOW")
        ).upper()

        try:
            failed_attempts = max(
                0, int(record.get("failed_attempts", 0))
            )
        except (ValueError, TypeError):
            failed_attempts = 0

        base_score = THREAT_SCORES.get(threat_level, 10)

        login_score = min(failed_attempts * 3, 30)

        total_score = min(base_score + login_score, 100)

        if total_score >= 85:
            category = "CRITICAL"
        elif total_score >= 65:
            category = "HIGH"
        elif total_score >= 35:
            category = "MEDIUM"
        else:
            category = "LOW"

        result = {
            "ip_address": ip_address,
            "base_score": base_score,
            "login_score": login_score,
            "total_score": total_score,
            "risk_category": category
        }

        results.append(result)

        print("\nIP Address:", ip_address)
        print("Base Score:", base_score)
        print("Login Score:", login_score)
        print("Total Risk Score:", total_score)
        print("Risk Category:", category)

    print("\nThreat scoring completed!")
    print("Total records scored:", len(results))

    return results


if __name__ == "__main__":
    calculate_threat_score()
