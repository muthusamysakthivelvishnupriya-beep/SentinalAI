import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_SCORE_FILE = (
    PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
)


def load_ai_scores():

    if not AI_SCORE_FILE.exists():
        return []

    try:
        with open(AI_SCORE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("Data loading error:", error)
        return []


def analyze_ip_threats():

    records = load_ai_scores()

    valid_records = [
        record for record in records
        if isinstance(record, dict)
    ]

    ip_analytics = {}

    for record in valid_records:

        ip = record.get("ip_address")

        if not ip:
            continue

        try:
            score = float(record.get("final_threat_score", 0))
        except (ValueError, TypeError):
            continue

        if not 0 <= score <= 100:
            continue

        risk = str(
            record.get("final_risk_level", "UNKNOWN")
        ).upper()

        if ip not in ip_analytics:
            ip_analytics[ip] = {
                "ip_address": ip,
                "records": 0,
                "total_score": 0,
                "highest_score": 0,
                "risk_levels": Counter()
            }

        item = ip_analytics[ip]

        item["records"] += 1
        item["total_score"] += score
        item["highest_score"] = max(
            item["highest_score"], score
        )
        item["risk_levels"][risk] += 1

    results = []

    for item in ip_analytics.values():

        results.append({
            "ip_address": item["ip_address"],
            "records": item["records"],
            "average_score": round(
                item["total_score"] / item["records"], 2
            ),
            "highest_score": item["highest_score"],
            "most_common_risk": (
                item["risk_levels"].most_common(1)[0][0]
            )
        })

    results.sort(
        key=lambda item: item["average_score"],
        reverse=True
    )

    return results


def display_ip_analytics():

    results = analyze_ip_threats()

    print("\n======================================")
    print(" SENTINELAI - IP THREAT ANALYTICS")
    print("======================================")

    print("Total Unique IPs:", len(results))

    if not results:
        print("\nNo valid IP threat records found.")

    for item in results:

        print("\nIP Address:", item["ip_address"])
        print("Records:", item["records"])
        print("Average Risk Score:", item["average_score"])
        print("Highest Risk Score:", item["highest_score"])
        print("Risk Classification:", item["most_common_risk"])

    print("\nIP threat analytics completed!")


if __name__ == "__main__":
    display_ip_analytics()