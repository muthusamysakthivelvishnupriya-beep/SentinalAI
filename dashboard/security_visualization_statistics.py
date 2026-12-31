
import json
from pathlib import Path
from collections import Counter
from statistics import mean, median

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def calculate_visualization_statistics():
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

    valid_events = [
        event for event in events
        if isinstance(event, dict)
    ]

    risk_counts = Counter()
    scores = []

    for event in valid_events:
        risk = str(event.get("risk_level", "UNKNOWN")).upper()
        risk_counts[risk] += 1

        score = event.get(
            "final_threat_score",
            event.get("threat_score")
        )

        try:
            if score is not None:
                scores.append(float(score))
        except (ValueError, TypeError):
            continue

    statistics = {
        "total_events": len(valid_events),
        "risk_distribution": dict(risk_counts),
        "average_threat_score": round(mean(scores), 2) if scores else None,
        "median_threat_score": round(median(scores), 2) if scores else None,
        "scored_events": len(scores)
    }

    print("\n===== SECURITY VISUALIZATION STATISTICS =====")
    for key, value in statistics.items():
        print(f"{key}: {value}")

    return statistics


if __name__ == "__main__":
    calculate_visualization_statistics()
