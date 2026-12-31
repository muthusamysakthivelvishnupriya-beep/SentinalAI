
import json
from pathlib import Path
from collections import Counter
from statistics import mean, median

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def calculate_overall_statistics():
    if not EVENT_FILE.exists():
        print("Security incident file not found.")
        return {}

    with open(EVENT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        events = data.get("incidents", [])
    elif isinstance(data, list):
        events = data
    else:
        events = []

    if not isinstance(events, list):
        events = []

    events = [event for event in events if isinstance(event, dict)]

    risk_counts = Counter()
    scores = []

    for event in events:
        risk = str(event.get("risk_level", "UNKNOWN")).upper()
        risk_counts[risk] += 1

        score = event.get(
            "final_threat_score",
            event.get("threat_score")
        )

        try:
            if score is not None:
                numeric_score = float(score)
                if 0 <= numeric_score <= 100:
                    scores.append(numeric_score)
        except (ValueError, TypeError):
            pass

    statistics = {
        "total_security_events": len(events),
        "risk_distribution": dict(risk_counts),
        "scored_events": len(scores),
        "average_threat_score": round(mean(scores), 2) if scores else None,
        "median_threat_score": round(median(scores), 2) if scores else None,
        "highest_threat_score": max(scores) if scores else None,
        "lowest_threat_score": min(scores) if scores else None
    }

    print("\n===== SENTINELAI OVERALL SECURITY STATISTICS =====")

    for key, value in statistics.items():
        print(f"{key}: {value}")

    return statistics


if __name__ == "__main__":
    calculate_overall_statistics()
