
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "advanced_ai_analysis.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "recognized_threat_patterns.json"


def recognize_threat_patterns():

    print("\n======================================")
    print(" SENTINELAI - THREAT PATTERN RECOGNITION")
    print("======================================")

    if not INPUT_FILE.exists():
        print("AI analysis file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read AI analysis:", error)
        return

    if not isinstance(records, list):
        print("Invalid AI analysis format!")
        return

    recognized_patterns = []

    for record in records:

        if not isinstance(record, dict):
            continue

        features = record.get("features", {})

        if not isinstance(features, dict):
            features = {}

        failed = features.get("failed_attempts", 0)
        frequency = features.get("login_frequency", 0)
        probability = record.get("attack_probability", 0)

        try:
            failed = int(failed)
            frequency = int(frequency)
            probability = float(probability)
        except (ValueError, TypeError):
            probability = 0

        # Support models that return probability as a fraction.
        if 0 <= probability <= 1:
            probability *= 100

        patterns = []

        if failed >= 5:
            patterns.append("Repeated Failed Login Attempts")

        if frequency >= 10:
            patterns.append("Unusually High Login Frequency")

        if probability >= 70:
            patterns.append("High AI Attack Probability")

        if failed >= 3 and frequency >= 5:
            patterns.append("Combined Suspicious Login Activity")

        if not patterns:
            patterns.append("No Significant Suspicious Pattern")

        recognized_patterns.append({
            "ip_address": record.get("ip_address", "Unknown"),
            "recognized_patterns": patterns,
            "failed_attempts": failed,
            "login_frequency": frequency,
            "attack_probability_percent": round(probability, 2),
            "pattern_count": len([
                item for item in patterns
                if item != "No Significant Suspicious Pattern"
            ])
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(recognized_patterns, file, indent=4)

    print("\nRECOGNIZED THREAT PATTERNS")
    print("-" * 40)

    for item in recognized_patterns:
        print("\nIP Address:", item["ip_address"])

        for pattern in item["recognized_patterns"]:
            print("Pattern:", pattern)

    print("\nTotal IP records analyzed:", len(recognized_patterns))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    recognize_threat_patterns()
