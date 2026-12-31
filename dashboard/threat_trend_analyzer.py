import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

HISTORY_FILE = (
    PROJECT_ROOT / "logs" / "ai_analysis_history.json"
)


def load_history():

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("History loading error:", error)
        return []


def extract_scores(snapshot):

    records = snapshot.get("records", [])

    if not isinstance(records, list):
        return []

    scores = []

    for record in records:

        if not isinstance(record, dict):
            continue

        try:
            score = float(
                record.get(
                    "final_threat_score",
                    record.get("overall_risk_score")
                )
            )

            if 0 <= score <= 100:
                scores.append(score)

        except (ValueError, TypeError):
            continue

    return scores


def analyze_threat_trends():

    history = load_history()
    trend_results = []

    for index, snapshot in enumerate(history, start=1):

        if not isinstance(snapshot, dict):
            continue

        scores = extract_scores(snapshot)

        if not scores:
            continue

        average_score = round(
            sum(scores) / len(scores), 2
        )

        trend_results.append({
            "snapshot": index,
            "timestamp": snapshot.get(
                "timestamp",
                snapshot.get("generated_at", "Unknown")
            ),
            "record_count": len(scores),
            "average_score": average_score
        })

    if len(trend_results) >= 2:

        first_score = trend_results[0]["average_score"]
        latest_score = trend_results[-1]["average_score"]

        if latest_score > first_score:
            trend = "INCREASING"
        elif latest_score < first_score:
            trend = "DECREASING"
        else:
            trend = "UNCHANGED"

    else:
        trend = "INSUFFICIENT HISTORY"

    return {
        "total_snapshots": len(trend_results),
        "trend": trend,
        "history": trend_results
    }


def display_threat_trends():

    data = analyze_threat_trends()

    print("\n======================================")
    print(" SENTINELAI - THREAT TREND ANALYSIS")
    print("======================================")

    print("Valid Snapshots:", data["total_snapshots"])
    print("Overall Trend:", data["trend"])

    for item in data["history"]:

        print("\nSnapshot:", item["snapshot"])
        print("Timestamp:", item["timestamp"])
        print("Records:", item["record_count"])
        print("Average Score:", item["average_score"])

    print("\nThreat trend analysis completed!")


if __name__ == "__main__":
    display_threat_trends()