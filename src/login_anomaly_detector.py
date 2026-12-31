
from pathlib import Path
import json

LOG_FILE = Path("data/sample_logs.json")


def detect_suspicious_logins():

    print("\n===================================")
    print(" SENTINELAI LOGIN ANOMALY DETECTOR")
    print("===================================")

    if not LOG_FILE.exists():
        print("Login data file not found!")
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read login data:", error)
        return []

    if not isinstance(events, list):
        print("Invalid login data format!")
        return []

    failed_logins = {}

    for event in events:
        ip_address = event.get("ip_address", "Unknown")
        status = str(event.get("status", "")).lower()

        if status in ("failed", "failure", "failed_login"):
            failed_logins[ip_address] = (
                failed_logins.get(ip_address, 0) + 1
            )

    suspicious_events = []

    for ip_address, attempts in failed_logins.items():

        if attempts >= 3:
            risk = "HIGH"
        elif attempts >= 2:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        result = {
            "ip_address": ip_address,
            "failed_attempts": attempts,
            "risk_level": risk
        }

        suspicious_events.append(result)

        print("\nIP Address:", ip_address)
        print("Failed Attempts:", attempts)
        print("Risk Level:", risk)

    if not suspicious_events:
        print("\nNo failed login activity detected.")

    return suspicious_events


if __name__ == "__main__":
    detect_suspicious_logins()
