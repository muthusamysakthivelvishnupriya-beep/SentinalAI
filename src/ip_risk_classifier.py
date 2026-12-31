
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPUTATION_FILE = PROJECT_ROOT / "logs" / "ip_reputation_results.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "ip_risk_classification.json"


def classify_risks():
    if not REPUTATION_FILE.exists():
        print("IP reputation file not found:", REPUTATION_FILE)
        return

    try:
        with open(REPUTATION_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read reputation file:", error)
        return

    if not isinstance(records, list):
        print("Invalid reputation data format.")
        return

    results = []

    for record in records:
        if not isinstance(record, dict):
            continue

        try:
            score = float(record.get("reputation_score", 0))
        except (TypeError, ValueError):
            continue

        if score >= 90:
            risk = "CRITICAL"
            action = "Immediate investigation recommended"
        elif score >= 70:
            risk = "HIGH"
            action = "Priority investigation recommended"
        elif score >= 30:
            risk = "MEDIUM"
            action = "Monitor activity"
        else:
            risk = "LOW"
            action = "Continue routine monitoring"

        results.append({
            "ip_address": record.get("ip_address", "Unknown"),
            "reputation_score": score,
            "risk_level": risk,
            "recommended_action": action
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("IP risk classification completed.")
    print("IPs classified:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    classify_risks()
