
import json
from pathlib import Path
from collections import defaultdict

EVENT_FILE = Path("logs/security_event_history.json")


def analyze_ip_reputation():

    print("\n====================================")
    print(" SENTINELAI IP REPUTATION ANALYZER")
    print("====================================")

    if not EVENT_FILE.exists():
        print("Security event history not found!")
        return []

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read security events:", error)
        return []

    if not isinstance(events, list):
        print("Invalid security event data!")
        return []

    ip_data = defaultdict(int)

    for event in events:
        ip_address = event.get("ip_address", "Unknown")
        attempts = event.get("failed_attempts", 0)

        if ip_address != "Unknown":
            if isinstance(attempts, int) and attempts >= 0:
                ip_data[ip_address] += attempts

    results = []

    for ip_address, total_attempts in ip_data.items():

        if total_attempts >= 10:
            reputation = "CRITICAL"
        elif total_attempts >= 5:
            reputation = "HIGH"
        elif total_attempts >= 3:
            reputation = "MEDIUM"
        else:
            reputation = "LOW"

        result = {
            "ip_address": ip_address,
            "failed_attempts": total_attempts,
            "reputation": reputation
        }

        results.append(result)

        print("\nIP Address:", ip_address)
        print("Failed Attempts:", total_attempts)
        print("Reputation:", reputation)

    print("\nTotal IP addresses analyzed:", len(results))
    print("\nIP reputation analysis completed!")

    return results


if __name__ == "__main__":
    analyze_ip_reputation()
