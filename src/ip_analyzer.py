
import json
from pathlib import Path
from collections import defaultdict

LOG_FILE = Path("data/sample_logs.json")


def analyze_ip_activity():

    if not LOG_FILE.exists():
        print("Log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    ip_activity = defaultdict(
        lambda: {"success": 0, "failed": 0}
    )

    for event in logs:

        ip = event.get("ip_address", "Unknown")
        status = event.get("status", "").upper()

        if status == "SUCCESS":
            ip_activity[ip]["success"] += 1

        elif status == "FAILED":
            ip_activity[ip]["failed"] += 1

    print("=" * 50)
    print("       SENTINELAI IP ACTIVITY ANALYZER")
    print("=" * 50)

    for ip, activity in ip_activity.items():

        total = activity["success"] + activity["failed"]

        print("\nIP Address:", ip)
        print("Successful Logins:", activity["success"])
        print("Failed Logins:", activity["failed"])
        print("Total Events:", total)

    print("\n" + "=" * 50)


if __name__ == "__main__":
    analyze_ip_activity()
