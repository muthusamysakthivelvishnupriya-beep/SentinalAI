import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"

DANGEROUS_LEVELS = {"HIGH", "CRITICAL"}


def load_events():
    if not LOG_FILE.exists():
        print("Security log file not found.")
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("incidents", [])

        return []

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error loading security events: {error}")
        return []


def detect_threats():
    events = load_events()

    print("\n===== SENTINELAI LIVE THREAT ALERTS =====")

    threats = [
        event for event in events
        if isinstance(event, dict)
        and str(event.get("severity", "")).upper() in DANGEROUS_LEVELS
    ]

    if not threats:
        print("No HIGH or CRITICAL incidents found.")
        return

    print(f"Detected Threat Events: {len(threats)}")

    for index, event in enumerate(threats, start=1):
        print(f"\nThreat #{index}")
        print("Severity:", event.get("severity", "UNKNOWN"))
        print(
            "IP Address:",
            event.get("ip_address", event.get("ip", "Unknown"))
        )
        print("Message:", event.get("message", "No message"))
        print("Timestamp:", event.get("timestamp", "Unknown"))

    print("\nThreat detection completed.")


if __name__ == "__main__":
    detect_threats()