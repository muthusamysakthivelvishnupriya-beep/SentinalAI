import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_SCORE_FILE = (
    PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
)


def load_records():

    if not AI_SCORE_FILE.exists():
        return []

    try:
        with open(AI_SCORE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("Loading error:", error)
        return []


def generate_risk_distribution():

    records = load_records()

    distribution = Counter()
    score_ranges = {
        "0-24": 0,
        "25-49": 0,
        "50-74": 0,
        "75-100": 0
    }

    valid_count = 0

    for record in records:

        if not isinstance(record, dict):
            continue

        try:
            score = float(record.get("final_threat_score"))
        except (ValueError, TypeError):
            continue

        if not 0 <= score <= 100:
            continue

        valid_count += 1

        level = str(
            record.get("final_risk_level", "UNKNOWN")
        ).upper()

        distribution[level] += 1

        if score < 25:
            score_ranges["0-24"] += 1
        elif score < 50:
            score_ranges["25-49"] += 1
        elif score < 75:
            score_ranges["50-74"] += 1
        else:
            score_ranges["75-100"] += 1

    return {
        "total_records": valid_count,
        "risk_distribution": dict(distribution),
        "score_distribution": score_ranges
    }


def display_risk_distribution():

    data = generate_risk_distribution()

    print("\n==========================================")
    print(" SENTINELAI - RISK DISTRIBUTION ANALYTICS")
    print("==========================================")

    print("Total Valid Records:", data["total_records"])

    print("\nRISK LEVEL DISTRIBUTION")

    for level, count in data["risk_distribution"].items():
        print(level, ":", count)

    print("\nTHREAT SCORE RANGES")

    for score_range, count in data["score_distribution"].items():
        print(score_range, ":", count)

    print("\nRisk distribution analysis completed!")


if __name__ == "__main__":
    display_risk_distribution()