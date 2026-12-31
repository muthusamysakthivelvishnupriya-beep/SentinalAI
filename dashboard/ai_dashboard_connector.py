
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_SCORE_FILE = (
    PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
)

AI_HISTORY_FILE = (
    PROJECT_ROOT / "logs" / "ai_analysis_history.json"
)


def load_json_file(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data

    except (json.JSONDecodeError, OSError) as error:
        print("Data loading error:", error)
        return []


def get_ai_dashboard_data():

    scores = load_json_file(AI_SCORE_FILE)
    history = load_json_file(AI_HISTORY_FILE)

    if not isinstance(scores, list):
        scores = []

    if not isinstance(history, list):
        history = []

    valid_records = [
        item for item in scores
        if isinstance(item, dict)
    ]

    risk_distribution = {
        "CRITICAL": 0,
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    for item in valid_records:

        level = str(
            item.get("final_risk_level", "UNKNOWN")
        ).upper()

        if level in risk_distribution:
            risk_distribution[level] += 1

    score_values = []

    for item in valid_records:
        try:
            score = float(item.get("final_threat_score"))
            if 0 <= score <= 100:
                score_values.append(score)
        except (ValueError, TypeError):
            continue

    average_score = (
        round(sum(score_values) / len(score_values), 2)
        if score_values else 0
    )

    highest_risk = max(
        valid_records,
        key=lambda item: float(item.get("final_threat_score", 0))
        if str(item.get("final_threat_score", "")).replace(".", "", 1).isdigit()
        else 0,
        default=None
    )

    return {
        "total_ai_records": len(valid_records),
        "average_risk_score": average_score,
        "risk_distribution": risk_distribution,
        "highest_risk_record": highest_risk,
        "analysis_history_count": len(history),
        "ai_records": valid_records,
        "data_status": "AVAILABLE" if valid_records else "NO DATA"
    }


def display_ai_dashboard_data():

    data = get_ai_dashboard_data()

    print("\n======================================")
    print(" SENTINELAI - AI DASHBOARD CONNECTOR")
    print("======================================")

    print("Data Status:", data["data_status"])
    print("Total AI Records:", data["total_ai_records"])
    print("Average Risk Score:", data["average_risk_score"])
    print("Analysis History:", data["analysis_history_count"])

    print("\nRISK DISTRIBUTION")

    for level, count in data["risk_distribution"].items():
        print(level, ":", count)

    highest = data["highest_risk_record"]

    if highest:
        print("\nHIGHEST RISK RECORD")
        print("IP Address:", highest.get("ip_address"))
        print("Score:", highest.get("final_threat_score"))
        print("Risk:", highest.get("final_risk_level"))

    print("\nAI dashboard data loaded successfully!")


if __name__ == "__main__":
    display_ai_dashboard_data()
