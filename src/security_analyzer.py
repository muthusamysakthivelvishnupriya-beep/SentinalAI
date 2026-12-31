
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")


def classify_risk(attempts):

    if attempts >= 10:
        return "CRITICAL"
    elif attempts >= 5:
        return "HIGH"
    elif attempts >= 3:
        return "MEDIUM"
    elif attempts >= 1:
        return "LOW"
    return "SAFE"


def run_security_analysis():

    if not LOG_FILE.exists():
        print("Log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    failed = Counter()
    successful = Counter()

    for event in logs:

        ip = event.get("ip_address", "Unknown")
        status = event.get("status", "").upper()

        if status == "FAILED":
            failed[ip] += 1

        elif status == "SUCCESS":
            successful[ip] += 1

    print("=" * 50)
    print("       SENTINELAI SECURITY ANALYSIS")
    print("=" * 50)

    print("Total Events:", len(logs))
    print("Successful Logins:", sum(successful.values()))
    print("Failed Logins:", sum(failed.values()))

    print("\nIP RISK ANALYSIS")
    print("-" * 50)

    for ip in set(failed) | set(successful):

        attempts = failed[ip]
        risk = classify_risk(attempts)

        print("\nIP Address:", ip)
        print("Successful:", successful[ip])
        print("Failed:", attempts)
        print("Risk Level:", risk)

    print("\n" + "=" * 50)
    print("Security analysis completed!")
    print("=" * 50)


if __name__ == "__main__":
    run_security_analysis()
