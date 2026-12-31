
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

LOG_FILE = Path("data/sample_logs.json")


def calculate_login_behavior_risk():

    print("\n======================================")
    print(" SENTINELAI - LOGIN BEHAVIOUR SCORING")
    print("======================================")

    if not LOG_FILE.exists():
        print("Login log file not found!")
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            logs = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read logs:", error)
        return []

    if not isinstance(logs, list):
        print("Invalid log format!")
        return []

    activity = defaultdict(
        lambda: {
            "total": 0,
            "failed": 0,
            "unusual_time": 0
        }
    )

    for log in logs:

        if not isinstance(log, dict):
            continue

        ip = log.get("ip_address")

        if not ip:
            continue

        activity[ip]["total"] += 1

        status = str(log.get("status", "")).strip().lower()

        if status in ["failed", "failure"]:
            activity[ip]["failed"] += 1

        timestamp = log.get("timestamp")

        if timestamp:
            try:
                login_time = datetime.fromisoformat(
                    timestamp.replace("Z", "+00:00")
                )

                if login_time.hour < 6 or login_time.hour >= 22:
                    activity[ip]["unusual_time"] += 1

            except (ValueError, TypeError, AttributeError):
                pass

    if not activity:
        print("No login activity available!")
        return []

    results = []

    print("\nLOGIN BEHAVIOUR RISK REPORT")
    print("-" * 45)

    for ip, data in activity.items():

        failed_score = min(data["failed"] * 10, 50)
        frequency_score = min(
            max(data["total"] - 3, 0) * 5, 30
        )
        time_score = min(data["unusual_time"] * 10, 20)

        risk_score = min(
            failed_score + frequency_score + time_score,
            100
        )

        if risk_score >= 75:
            level = "CRITICAL"
        elif risk_score >= 50:
            level = "HIGH"
        elif risk_score >= 25:
            level = "MEDIUM"
        else:
            level = "LOW"

        record = {
            "ip_address": ip,
            "total_logins": data["total"],
            "failed_logins": data["failed"],
            "unusual_time_events": data["unusual_time"],
            "risk_score": risk_score,
            "risk_level": level
        }

        results.append(record)

        print("\nIP Address:", ip)
        print("Total Logins:", data["total"])
        print("Failed Logins:", data["failed"])
        print("Unusual Time Events:", data["unusual_time"])
        print("Risk Score:", risk_score, "/ 100")
        print("Risk Level:", level)

    print("\nLogin behaviour risk analysis completed!")

    return results


if __name__ == "__main__":
    calculate_login_behavior_risk()
