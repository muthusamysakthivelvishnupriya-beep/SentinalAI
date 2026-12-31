
import json
from pathlib import Path
from collections import defaultdict

LOG_FILE = Path("data/sample_logs.json")


def detect_multiple_ip_logins():

    print("\n======================================")
    print(" SENTINELAI - MULTIPLE IP DETECTOR")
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
        print("Invalid log format!")
        return

    account_ips = defaultdict(set)

    for log in logs:

        if not isinstance(log, dict):
            continue

        account = log.get("username") or log.get("user")

        ip = log.get("ip_address")

        if account and ip:
            account_ips[str(account)].add(ip)

    if not account_ips:
        print("No account and IP information found.")
        return

    print("\nMULTIPLE IP LOGIN ANALYSIS")
    print("-" * 45)

    for account, ips in account_ips.items():

        print("\nAccount:", account)
        print("Unique IP Addresses:", len(ips))

        for ip in sorted(ips):
            print(" -", ip)

        if len(ips) > 1:
            print("Status: MULTIPLE IP ACTIVITY DETECTED")
        else:
            print("Status: SINGLE IP ACTIVITY")

    print("\nMultiple IP analysis completed!")


if __name__ == "__main__":
    detect_multiple_ip_logins()
