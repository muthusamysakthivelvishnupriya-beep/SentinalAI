
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "logs" /
    "ai_threat_intelligence_enriched.json"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "logs" /
    "final_ai_threat_scores.json"
)

DATABASE_SCORES = {
    "CRITICAL": 100,
    "HIGH": 80,
    "MEDIUM": 50,
    "LOW": 20
}


def calculate_final_scores():

    print("\n======================================")
    print(" SENTINELAI - AI THREAT SCORING ENGINE")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Enriched threat intelligence file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read input:", error)
        return

    if not isinstance(records, list):
        print("Invalid input file format!")
        return

    results = []

    for record in records:

        if not isinstance(record, dict):
            continue

        ip = record.get("ip_address", "Unknown")

        try:
            ai_score = float(record.get("overall_risk_score", 0))
        except (ValueError, TypeError):
            ai_score = 0

        ai_score = max(0, min(ai_score, 100))

        database_level = str(
            record.get("database_threat_level", "NOT FOUND")
        ).upper()

        if record.get("threat_database_match", False):
            database_score = DATABASE_SCORES.get(
                database_level, 0
            )
        else:
            database_score = 0

        final_score = round(
            (ai_score * 0.70) +
            (database_score * 0.30),
            2
        )

        if final_score >= 85:
            risk_level = "CRITICAL"
        elif final_score >= 65:
            risk_level = "HIGH"
        elif final_score >= 35:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        results.append({
            "ip_address": ip,
            "ai_risk_score": round(ai_score, 2),
            "database_risk_score": database_score,
            "final_threat_score": final_score,
            "final_risk_level": risk_level
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nFINAL THREAT SCORING RESULTS")
    print("-" * 40)

    for item in results:
        print("\nIP Address:", item["ip_address"])
        print("Final Score:", item["final_threat_score"])
        print("Risk Level:", item["final_risk_level"])

    print("\nTotal scored records:", len(results))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    calculate_final_scores()
