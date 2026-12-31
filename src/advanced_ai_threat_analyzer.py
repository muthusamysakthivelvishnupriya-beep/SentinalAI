
import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.ai_analysis_config import (
    AI_ANALYSIS_SETTINGS,
    AI_ANALYSIS_RESULT_FILE
)

from ai_threat_detector import predict_login_activity

INPUT_FILE = PROJECT_ROOT / "data" / "sample_logs.json"


def analyze_threats():

    print("\n======================================")
    print(" SENTINELAI - ADVANCED AI THREAT ANALYZER")
    print("======================================")

    if not AI_ANALYSIS_SETTINGS["ai_analysis_enabled"]:
        print("AI analysis is disabled!")
        return

    if not INPUT_FILE.exists():
        print("Sample login data not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            logs = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read login data:", error)
        return

    if not isinstance(logs, list):
        print("Invalid login data format!")
        return

    grouped = {}

    for record in logs:

        if not isinstance(record, dict):
            continue

        ip = record.get("ip_address", "Unknown")

        if ip not in grouped:
            grouped[ip] = {
                "total": 0,
                "failed": 0,
                "hours": [],
                "unique_ips": set()
            }

        grouped[ip]["total"] += 1

        status = str(record.get("status", "")).lower()

        if status in ["failed", "failure"]:
            grouped[ip]["failed"] += 1

        timestamp = record.get("timestamp", "")

        try:
            hour = datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            ).hour

            grouped[ip]["hours"].append(hour)

        except (ValueError, TypeError):
            pass

        grouped[ip]["unique_ips"].add(ip)

    results = []

    for ip, activity in grouped.items():

        hours = activity["hours"]

        average_hour = (
            sum(hours) / len(hours)
            if hours else 12
        )

        features = {
            "failed_attempts": activity["failed"],
            "login_hour": int(average_hour),
            "unique_ips": len(activity["unique_ips"]),
            "login_frequency": activity["total"]
        }

        try:
            prediction = predict_login_activity(features)

            if isinstance(prediction, dict):
                prediction_label = prediction.get(
                    "prediction",
                    prediction.get("label", str(prediction))
                )
                probability = prediction.get(
                    "probability",
                    prediction.get("attack_probability", 0)
                )

            else:
                prediction_label = str(prediction)
                probability = 0

            result = {
                "ip_address": ip,
                "features": features,
                "ai_prediction": str(prediction_label),
                "attack_probability": probability,
                "analysis_time": datetime.now().isoformat(
                    timespec="seconds"
                )
            }

            results.append(result)

            print("\nIP Address:", ip)
            print("AI Prediction:", prediction_label)
            print("Attack Probability:", probability)

        except Exception as error:
            print(f"Prediction failed for {ip}: {error}")

    AI_ANALYSIS_RESULT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(AI_ANALYSIS_RESULT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, default=list)

    print("\nAI threat analysis completed!")
    print("Analyzed IP addresses:", len(results))
    print("Saved at:", AI_ANALYSIS_RESULT_FILE)


if __name__ == "__main__":
    analyze_threats()
