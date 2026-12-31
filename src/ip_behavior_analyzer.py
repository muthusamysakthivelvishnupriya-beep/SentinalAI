
import json
from pathlib import Path
from collections import defaultdict

EVENT_FILE = Path("logs/security_event_history.json")


def analyze_ip_behavior():

    print("\n====================================")
    print(" SENTINELAI - IP BEHAVIOUR ANALYZER")
    print("====================================")

    if not EVENT_FILE.exists():
        print("Security event history not found!")
        return []

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("File error:", error)
        return []

    if not isinstance(events, list):
        print("Invalid event history format!")
        return []

    ip_activity = defaultdict(int)

    for event in events:

        if not isinstance(event, dict):
            continue

        ip_address = event.get("ip_address")

        try:
            failed_attempts = max(
                0, int(event.get("failed_attempts", 0))
            )
        except (ValueError, TypeError):
            failed_attempts = 0

        if ip_address:
            ip_activity[ip_address] += failed_attempts

    results = []

    print("\nIP BEHAVIOUR ANALYSIS")
    print("-" * 40)

    for ip_address, attempts in ip_activity.items():

        if attempts >= 10:
            behaviour = "Highly Suspicious"
        elif attempts >= 5:
            behaviour = "Suspicious"
        elif attempts >= 3:
            behaviour = "Unusual"
        else:
            behaviour = "Normal"

        result = {
            "ip_address": ip_address,
            "failed_attempts": attempts,
            "behaviour": behaviour
        }

        results.append(result)

        print("IP Address:", ip_address)
        print("Failed Attempts:", attempts)
        print("Behaviour:", behaviour)
        print("-" * 40)

    print("Behaviour analysis completed!")
    print("IPs analyzed:", len(results))

    return results


if __name__ == "__main__":
    analyze_ip_behavior()
