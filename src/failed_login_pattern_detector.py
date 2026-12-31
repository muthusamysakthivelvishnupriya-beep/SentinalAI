
import json
from pathlib import Path
from collections import defaultdict

LOG_FILE = Path("data/sample_logs.json")


def detect_failed_login_patterns():

    print("\n======================================")
    print(" SENTINELAI - FAILED LOGIN DETECTOR")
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

    failed_attempts = defaultdict(int)

    for log in logs:

        if not isinstance(log, dict):
            continue

        ip = log.get("ip_address", "Unknown")
        status = str(log.get("status", "")).strip().lower()

        if status in ["failed", "failure"]:
            failed_attempts[ip] += 1

    if not failed_attempts:
        print("No failed login attempts found!")
        return

    print("\nFAILED LOGIN PATTERNS")
    print("-" * 45)

    for ip, attempts in failed_attempts.items():

        if attempts >= 10:
            risk = "CRITICAL"
        elif attempts >= 5:
            risk = "HIGH"
        elif attempts >= 3:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        print("\nIP Address:", ip)
        print("Failed Attempts:", attempts)
        print("Risk Level:", risk)

    print("\nFailed login pattern analysis completed!")


if __name__ == "__main__":
    detect_failed_login_patterns()
