import json
import statistics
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


def calculate_threat_statistics():

    records = load_records()

    scores = []
    risk_counts = Counter()
    unique_ips = set()

    for record in records:

        if not isinstance(record, dict):
            continue

        try:
            score = float(record.get("final_threat_score"))

            if not 0 <= score <= 100:
                continue

        except (ValueError, TypeError):
            continue

        scores.append(score)

        ip = record.get("ip_address")

        if ip:
            unique_ips.add(ip)

        level = str(
            record.get("final_risk_level", "UNKNOWN")
        ).upper()

        risk_counts[level] += 1

    if not scores:

        return {
            "total_records": 0,
            "unique_ips": 0,
            "average_score": 0,
            "maximum_score": 0,
            "minimum_score": 0,
            "median_score": 0,
            "risk_distribution": {}
        }

    return {
        "total_records": len(scores),
        "unique_ips": len(unique_ips),
        "average_score": round(statistics.mean(scores), 2),
        "maximum_score": max(scores),
        "minimum_score": min(scores),
        "median_score": round(statistics.median(scores), 2),
        "risk_distribution": dict(risk_counts)
    }


def display_threat_statistics():

    data = calculate_threat_statistics()

    print("\n======================================")
    print(" SENTINELAI - THREAT STATISTICS")
    print("======================================")

    print("Total Records:", data["total_records"])
    print("Unique IPs:", data["unique_ips"])
    print("Average Score:", data["average_score"])
    print("Maximum Score:", data["maximum_score"])
    print("Minimum Score:", data["minimum_score"])
    print("Median Score:", data["median_score"])

    print("\nRISK DISTRIBUTION")

    for level, count in data["risk_distribution"].items():
        print(level, ":", count)

    print("\nThreat statistics calculated successfully!")


if __name__ == "__main__":
    display_threat_statistics()