import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def read_security_logs():
    if not LOG_FILE.exists():
        print("Security log file not found.")
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            incidents = data
        elif isinstance(data, dict):
            incidents = data.get("incidents", [])
        else:
            incidents = []

        return [
            incident for incident in incidents
            if isinstance(incident, dict)
        ]

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error reading security logs: {error}")
        return []


def display_latest_logs(limit=10):
    incidents = read_security_logs()

    if not incidents:
        print("No security incidents available.")
        return

    latest_logs = incidents[-limit:]

    print("\n===== LIVE SECURITY LOGS =====")

    for incident in reversed(latest_logs):
        timestamp = incident.get("timestamp", "Unknown")
        severity = incident.get("severity", "UNKNOWN")
        ip = incident.get(
            "ip_address",
            incident.get("ip", "Unknown")
        )
        message = incident.get("message", "No message")

        print(f"\nTime: {timestamp}")
        print(f"Severity: {severity}")
        print(f"IP Address: {ip}")
        print(f"Message: {message}")


if __name__ == "__main__":
    display_latest_logs()