
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")

MAX_FAILED_ATTEMPTS = 3


def detect_threats():

    if not LOG_FILE.exists():
        print("Security log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    failed_attempts = Counter()

    for event in logs:

        if event.get("status", "").upper() == "FAILED":

            ip = event.get("ip_address", "Unknown")
            failed_attempts[ip] += 1

    print("=" * 45)
    print("       SENTINELAI THREAT DETECTOR")
    print("=" * 45)

    threats_found = False

    for ip, count in failed_attempts.items():

        if count >= MAX_FAILED_ATTEMPTS:

            threats_found = True

            print("WARNING: Suspicious Login Activity!")
            print("IP Address:", ip)
            print("Failed Attempts:", count)
            print("Risk Level: HIGH")
            print("-" * 45)

    if not threats_found:
        print("No suspicious login activity detected.")

    print("=" * 45)


if __name__ == "__main__":
    detect_threats()
