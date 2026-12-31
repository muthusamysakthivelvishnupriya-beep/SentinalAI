import json
from pathlib import Path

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


def compare_threat_risks():

    records = load_records()
    valid_records = []

    for record in records:

        if not isinstance(record, dict):
            continue

        try:
            score = float(record.get("final_threat_score"))

            if not 0 <= score <= 100:
                continue

        except (ValueError, TypeError):
            continue

        valid_records.append({
            "ip_address": record.get("ip_address", "Unknown"),
            "risk_level": record.get("final_risk_level", "UNKNOWN"),
            "score": score
        })

    valid_records.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    if not valid_records:
        return {
            "total_records": 0,
            "highest_risk": None,
            "lowest_risk": None,
            "average_score": 0,
            "comparisons": []
        }

    average_score = round(
        sum(item["score"] for item in valid_records)
        / len(valid_records),
        2
    )

    return {
        "total_records": len(valid_records),
        "highest_risk": valid_records[0],
        "lowest_risk": valid_records[-1],
        "average_score": average_score,
        "comparisons": valid_records
    }


def display_risk_comparison():

    data = compare_threat_risks()

    print("\n======================================")
    print(" SENTINELAI - THREAT RISK COMPARISON")
    print("======================================")

    print("Total Records:", data["total_records"])
    print("Average Risk Score:", data["average_score"])

    if data["highest_risk"]:

        print("\nHIGHEST RISK")

        print(
            "IP:",
            data["highest_risk"]["ip_address"]
        )

        print(
            "Score:",
            data["highest_risk"]["score"]
        )

        print(
            "Level:",
            data["highest_risk"]["risk_level"]
        )

        print("\nLOWEST RISK")

        print(
            "IP:",
            data["lowest_risk"]["ip_address"]
        )

        print(
            "Score:",
            data["lowest_risk"]["score"]
        )

        print(
            "Level:",
            data["lowest_risk"]["risk_level"]
        )

        print("\nTOP THREAT RECORDS")

        for item in data["comparisons"][:5]:

            print(
                item["ip_address"],
                "|",
                item["score"],
                "|",
                item["risk_level"]
            )

    else:
        print("\nNo valid threat records available.")

    print("\nThreat risk comparison completed!")


if __name__ == "__main__":
    display_risk_comparison()