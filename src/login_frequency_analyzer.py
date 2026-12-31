
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")


def analyze_login_frequency():

    print("\n======================================")
    print(" SENTINELAI - LOGIN FREQUENCY ANALYZER")
    print("======================================")

    if not LOG_FILE.exists():
        print("Login log file not found!")
        return

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            logs = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read logs:", error)
        return

    if not isinstance(logs, list):
        print("Invalid login log format!")
        return

    ip_counts = Counter(
        log.get("ip_address", "Unknown")
        for log in logs
        if isinstance(log, dict) and log.get("ip_address")
    )

    if not ip_counts:
        print("No login activity found!")
        return

    print("\nLOGIN FREQUENCY REPORT")
    print("-" * 45)

    for ip, count in ip_counts.most_common():

        if count >= 10:
            level = "VERY HIGH"
        elif count >= 5:
            level = "HIGH"
        elif count >= 3:
            level = "MODERATE"
        else:
            level = "NORMAL"

        print("\nIP Address:", ip)
        print("Login Events:", count)
        print("Frequency Level:", level)

    print("\nLogin frequency analysis completed!")


if __name__ == "__main__":
    analyze_login_frequency()
