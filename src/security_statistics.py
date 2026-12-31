
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")


def calculate_statistics():

    if not LOG_FILE.exists():
        print("Log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    total_events = len(logs)

    success_count = 0
    failed_count = 0

    ip_counter = Counter()
    failed_ip_counter = Counter()

    for event in logs:

        ip = event.get("ip_address", "Unknown")
        status = event.get("status", "").upper()

        ip_counter[ip] += 1

        if status == "SUCCESS":
            success_count += 1

        elif status == "FAILED":
            failed_count += 1
            failed_ip_counter[ip] += 1

    unique_ips = len(ip_counter)

    print("=" * 50)
    print("       SENTINELAI SECURITY STATISTICS")
    print("=" * 50)

    print("Total Events:", total_events)
    print("Successful Logins:", success_count)
    print("Failed Logins:", failed_count)
    print("Unique IP Addresses:", unique_ips)

    print("\nMost Active IP Addresses:")

    for ip, count in ip_counter.most_common():
        print(ip, ":", count, "events")

    print("\nMost Failed Login Attempts:")

    for ip, count in failed_ip_counter.most_common():
        print(ip, ":", count, "failed attempts")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    calculate_statistics()
