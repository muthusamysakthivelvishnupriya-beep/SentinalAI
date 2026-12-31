
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_FILE = PROJECT_ROOT / "logs" / "advanced_ai_analysis.json"
BEHAVIOR_FILE = PROJECT_ROOT / "logs" / "behavioral_anomalies.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "ai_risk_predictions.json"


def normalize_probability(value):

    try:
        probability = float(value)
    except (ValueError, TypeError):
        return 0.0

    if 0 <= probability <= 1:
        probability *= 100

    return max(0.0, min(probability, 100.0))


def generate_ai_risk_predictions():

    print("\n======================================")
    print(" SENTINELAI - AI RISK PREDICTION")
    print("======================================")

    if not AI_FILE.exists() or not BEHAVIOR_FILE.exists():
        print("Required AI or behavior analysis file not found!")
        return

    try:
        with open(AI_FILE, "r", encoding="utf-8") as file:
            ai_records = json.load(file)

        with open(BEHAVIOR_FILE, "r", encoding="utf-8") as file:
            behavior_records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read analysis files:", error)
        return

    if not isinstance(ai_records, list) or not isinstance(behavior_records, list):
        print("Invalid analysis file format!")
        return

    behavior_lookup = {}

    for item in behavior_records:
        if isinstance(item, dict):
            ip = item.get("ip_address", "Unknown")
            behavior_lookup[ip] = item

    predictions = []

    for record in ai_records:

        if not isinstance(record, dict):
            continue

        ip = record.get("ip_address", "Unknown")

        probability = normalize_probability(
            record.get("attack_probability", 0)
        )

        behavior = behavior_lookup.get(ip, {})

        try:
            behavior_score = float(
                behavior.get("behavioral_risk_score", 0)
            )
        except (ValueError, TypeError):
            behavior_score = 0

        behavior_score = max(0, min(behavior_score, 100))

        # Combine model probability and behavioral score.
        overall_score = round(
            (probability * 0.60) +
            (behavior_score * 0.40),
            2
        )

        if overall_score >= 85:
            risk_level = "CRITICAL"
        elif overall_score >= 65:
            risk_level = "HIGH"
        elif overall_score >= 35:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        predictions.append({
            "ip_address": ip,
            "ai_attack_probability": round(probability, 2),
            "behavioral_risk_score": round(behavior_score, 2),
            "overall_risk_score": overall_score,
            "predicted_risk_level": risk_level,
            "prediction_status": "ANALYZED"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(predictions, file, indent=4)

    print("\nAI RISK PREDICTION RESULTS")
    print("-" * 40)

    for item in predictions:
        print("\nIP Address:", item["ip_address"])
        print("Overall Risk Score:", item["overall_risk_score"])
        print("Predicted Risk:", item["predicted_risk_level"])

    print("\nTotal predictions:", len(predictions))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_ai_risk_predictions()
