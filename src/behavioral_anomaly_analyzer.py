
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "advanced_ai_analysis.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "behavioral_anomalies.json"


def analyze_behavioral_anomalies():

    print("\n======================================")
    print(" SENTINELAI - BEHAVIORAL ANOMALY ANALYSIS")
    print("======================================")

    if not INPUT_FILE.exists():
        print("AI analysis file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read analysis data:", error)
        return

    if not isinstance(records, list):
        print("Invalid analysis format!")
        return

    anomalies = []

    for record in records:

        if not isinstance(record, dict):
            continue

        features = record.get("features", {})

        if not isinstance(features, dict):
            features = {}

        try:
            failed = int(features.get("failed_attempts", 0))
            total = int(features.get("login_frequency", 0))
            login_hour = int(features.get("login_hour", 12))
        except (ValueError, TypeError):
            continue

        failed_ratio = (
            (failed / total) * 100
            if total > 0 else 0
        )

        detected_anomalies = []
        risk_score = 0

        if failed_ratio >= 50 and total >= 2:
            detected_anomalies.append(
                "High Failed Login Ratio"
            )
            risk_score += 35

        if total >= 10:
            detected_anomalies.append(
                "Unusually High Login Frequency"
            )
            risk_score += 25

        if login_hour < 6 or login_hour >= 22:
            detected_anomalies.append(
                "Unusual Login Time"
            )
            risk_score += 20

        if failed >= 5:
            detected_anomalies.append(
                "Repeated Failed Login Behavior"
            )
            risk_score += 20

        risk_score = min(risk_score, 100)

        if risk_score >= 75:
            risk_level = "CRITICAL"
        elif risk_score >= 50:
            risk_level = "HIGH"
        elif risk_score >= 25:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        anomalies.append({
            "ip_address": record.get("ip_address", "Unknown"),
            "total_logins": total,
            "failed_logins": failed,
            "failed_login_ratio": round(failed_ratio, 2),
            "login_hour": login_hour,
            "detected_anomalies": detected_anomalies,
            "behavioral_risk_score": risk_score,
            "behavioral_risk_level": risk_level
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(anomalies, file, indent=4)

    print("\nBEHAVIORAL ANALYSIS RESULTS")
    print("-" * 40)

    for item in anomalies:
        print("\nIP Address:", item["ip_address"])
        print("Risk Score:", item["behavioral_risk_score"])
        print("Risk Level:", item["behavioral_risk_level"])
        print("Anomalies:", item["detected_anomalies"])

    print("\nTotal records analyzed:", len(anomalies))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    analyze_behavioral_anomalies()
