
import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("data/sample_logs.json")


def detect_unusual_login_times():

    print("\n======================================")
    print(" SENTINELAI - UNUSUAL LOGIN DETECTOR")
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

    unusual_count = 0

    for log in logs:

        if not isinstance(log, dict):
            continue

        timestamp = log.get("timestamp")
        ip = log.get("ip_address", "Unknown")

        if not timestamp:
            continue

        try:
            login_time = datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            )

        except (ValueError, TypeError):
            print("Invalid timestamp for IP:", ip)
            continue

        hour = login_time.hour

        if hour < 6 or hour >= 22:

            unusual_count += 1

            print("\nUNUSUAL LOGIN TIME DETECTED")
            print("IP Address:", ip)
            print("Timestamp:", timestamp)
            print("Hour:", hour)
            print("Status:", "Outside normal hours")

    if unusual_count == 0:
        print("\nNo unusual login times detected.")

    print("\nTotal unusual login events:", unusual_count)
    print("\nLogin time analysis completed!")


if __name__ == "__main__":
    detect_unusual_login_times()
