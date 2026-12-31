
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RISK_FILE = PROJECT_ROOT / "logs" / "ip_risk_classification.json"
GEO_FILE = PROJECT_ROOT / "logs" / "ip_geographic_results.json"

OUTPUT_FILE = PROJECT_ROOT / "logs" / "ip_intelligence_results.json"


def load_json(path):
    if not path.exists():
        print("Required file not found:", path)
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read file:", error)
        return None


def correlate_intelligence():
    risk_records = load_json(RISK_FILE)
    geo_records = load_json(GEO_FILE)

    if not isinstance(risk_records, list):
        print("Invalid IP risk data.")
        return

    if not isinstance(geo_records, list):
        print("Invalid geographic IP data.")
        return

    geo_lookup = {
        record.get("ip_address"): record
        for record in geo_records
        if isinstance(record, dict)
    }

    results = []

    for risk in risk_records:
        if not isinstance(risk, dict):
            continue

        ip = risk.get("ip_address")
        geo = geo_lookup.get(ip, {})

        results.append({
            "ip_address": ip,
            "reputation_score": risk.get("reputation_score", 0),
            "risk_level": risk.get("risk_level", "UNKNOWN"),
            "recommended_action": risk.get("recommended_action", ""),
            "network_category": geo.get(
                "network_category", "Unknown"
            ),
            "geographic_location": geo.get(
                "geographic_location", "Unknown"
            )
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("Threat intelligence correlation completed.")
    print("Correlated IP records:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    correlate_intelligence()
