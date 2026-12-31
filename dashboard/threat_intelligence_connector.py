import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ENRICHED_FILE = (
    PROJECT_ROOT / "logs" / "ai_threat_intelligence_enriched.json"
)

DATABASE_FILE = (
    PROJECT_ROOT / "data" / "ip_threat_database.json"
)


def load_json_file(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Data loading error:", error)
        return []


def get_threat_intelligence_data():

    enriched_records = load_json_file(ENRICHED_FILE)
    database_records = load_json_file(DATABASE_FILE)

    if not isinstance(enriched_records, list):
        enriched_records = []

    if not isinstance(database_records, list):
        database_records = []

    enriched_records = [
        record for record in enriched_records
        if isinstance(record, dict)
    ]

    database_records = [
        record for record in database_records
        if isinstance(record, dict)
    ]

    matched = [
        record for record in enriched_records
        if record.get("database_match") is True
        or record.get("matched") is True
    ]

    distribution = {
        "CRITICAL": 0,
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    for record in enriched_records:

        level = str(
            record.get(
                "threat_level",
                record.get("risk_level", "UNKNOWN")
            )
        ).upper()

        if level in distribution:
            distribution[level] += 1

    return {
        "total_enriched_records": len(enriched_records),
        "total_database_records": len(database_records),
        "matched_records": len(matched),
        "unmatched_records": len(enriched_records) - len(matched),
        "threat_distribution": distribution,
        "records": enriched_records,
        "data_status": (
            "AVAILABLE" if enriched_records else "NO DATA"
        )
    }


def display_threat_intelligence_data():

    data = get_threat_intelligence_data()

    print("\n============================================")
    print(" SENTINELAI - THREAT INTELLIGENCE CONNECTOR")
    print("============================================")

    print("Data Status:", data["data_status"])
    print("Enriched Records:", data["total_enriched_records"])
    print("Database Records:", data["total_database_records"])
    print("Database Matches:", data["matched_records"])
    print("Unmatched Records:", data["unmatched_records"])

    print("\nTHREAT DISTRIBUTION")

    for level, count in data["threat_distribution"].items():
        print(level, ":", count)

    print("\nThreat intelligence data loaded successfully!")


if __name__ == "__main__":
    display_threat_intelligence_data()