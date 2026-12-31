
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("data/sample_logs.json")

THREAT_THRESHOLD = 3


def detect_repeated_threats():

    if not LOG_FILE.exists():
        print("Log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    failed_ips = Counter()

    for event in logs:

        if event.get("status", "").upper() == "FAILED":

            ip = event.get("ip_address", "Unknown")
            failed_ips[ip] += 1

    print("=" * 50)
    print("     SENTINELAI REPEATED THREAT DETECTOR")
    print("=" * 50)

    detected = False

    for ip, count in failed_ips.items():

        if count >= THREAT_THRESHOLD:

            detected = True

            print("\nRepeated Threat Detected!")
            print("Source IP:", ip)
            print("Failed Attempts:", count)
            print("Threat Status: SUSPICIOUS")

    if not detected:
        print("No repeated threats detected.")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    detect_repeated_threats()
