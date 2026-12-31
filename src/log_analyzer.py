
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")


def analyze_logs():

    if not LOG_FILE.exists():
        print("Security log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    total_events = len(logs)

    successful_logins = 0
    failed_logins = 0

    ip_counter = Counter()

    for event in logs:

        ip = event.get("ip_address", "Unknown")
        status = event.get("status", "").upper()

        ip_counter[ip] += 1

        if status == "SUCCESS":
            successful_logins += 1

        elif status == "FAILED":
            failed_logins += 1

    print("=" * 45)
    print("       SENTINELAI LOG ANALYZER")
    print("=" * 45)

    print("Total Security Events:", total_events)
    print("Successful Logins:", successful_logins)
    print("Failed Logins:", failed_logins)

    print("\nIP Activity Summary:")

    for ip, count in ip_counter.items():
        print(f"{ip}: {count} events")

    print("=" * 45)


if __name__ == "__main__":
    analyze_logs()
