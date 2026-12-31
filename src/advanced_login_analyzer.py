
import json
from pathlib import Path
from collections import defaultdict

LOG_FILE = Path("data/sample_logs.json")


def analyze_login_activity():

    print("\n======================================")
    print(" SENTINELAI - ADVANCED LOGIN ANALYZER")
    print("======================================")

    if not LOG_FILE.exists():
        print("Login log file not found!")
        return

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            logs = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read login logs:", error)
        return

    if not isinstance(logs, list):
        print("Invalid log format! Expected a JSON list.")
        return

    ip_activity = defaultdict(
        lambda: {"successful": 0, "failed": 0}
    )

    for log in logs:

        if not isinstance(log, dict):
            continue

        ip = log.get("ip_address", "Unknown")
        status = str(log.get("status", "")).strip().lower()

        if status in ["success", "successful"]:
            ip_activity[ip]["successful"] += 1

        elif status in ["failed", "failure"]:
            ip_activity[ip]["failed"] += 1

    if not ip_activity:
        print("No valid login activity found!")
        return

    print("\nLOGIN ACTIVITY SUMMARY")
    print("-" * 45)

    for ip, activity in ip_activity.items():

        total = activity["successful"] + activity["failed"]

        print("\nIP Address:", ip)
        print("Successful Logins:", activity["successful"])
        print("Failed Logins:", activity["failed"])
        print("Total Attempts:", total)

    print("\nLogin activity analysis completed!")


if __name__ == "__main__":
    analyze_login_activity()
