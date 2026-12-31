
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_FILE = PROJECT_ROOT / "logs" / "ai_risk_predictions.json"
DATABASE_FILE = PROJECT_ROOT / "data" / "ip_threat_database.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "ai_threat_intelligence_enriched.json"


def load_json_file(file_path):
    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("File reading error:", error)
        return []


def integrate_threat_intelligence():

    print("\n==========================================")
    print(" SENTINELAI - THREAT INTELLIGENCE INTEGRATION")
    print("==========================================")

    ai_records = load_json_file(AI_FILE)
    threat_records = load_json_file(DATABASE_FILE)

    if not ai_records:
        print("No AI risk predictions found. Run Step 5 first.")
        return

    threat_lookup = {}

    for record in threat_records:
        if isinstance(record, dict):
            ip = record.get("ip_address")
            if ip:
                threat_lookup[ip] = record

    enriched_records = []

    for record in ai_records:

        if not isinstance(record, dict):
            continue

        ip = record.get("ip_address", "Unknown")
        threat_data = threat_lookup.get(ip)

        if threat_data:
            database_match = True
            database_level = threat_data.get("threat_level", "UNKNOWN")
            classification = threat_data.get(
                "classification", "Not Available"
            )
            source = threat_data.get("source", "Local Threat Database")
        else:
            database_match = False
            database_level = "NOT FOUND"
            classification = "No matching database record"
            source = "No local database match"

        enriched_records.append({
            **record,
            "threat_database_match": database_match,
            "database_threat_level": database_level,
            "database_classification": classification,
            "threat_intelligence_source": source
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(enriched_records, file, indent=4)

    print("\nINTEGRATION RESULTS")
    print("-" * 40)
    print("Total AI records:", len(ai_records))
    print("Database matches:", sum(
        item["threat_database_match"] for item in enriched_records
    ))
    print("No database matches:", sum(
        not item["threat_database_match"] for item in enriched_records
    ))
    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    integrate_threat_intelligence()
