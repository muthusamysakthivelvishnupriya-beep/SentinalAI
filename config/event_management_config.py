
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

EVENT_SETTINGS = {
    "system_name": "SentinelAI",
    "event_management_enabled": True,
    "save_event_history": True,
    "minimum_event_level": "LOW",
    "supported_levels": [
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ],
    "event_status": [
        "OPEN",
        "UNDER_INVESTIGATION",
        "RESOLVED"
    ]
}

EVENT_DIRECTORY = PROJECT_ROOT / "logs"

SECURITY_EVENT_FILE = (
    EVENT_DIRECTORY / "managed_security_events.json"
)

INCIDENT_HISTORY_FILE = (
    EVENT_DIRECTORY / "incident_history.json"
)

EVENT_REPORT_FILE = (
    PROJECT_ROOT / "reports" / "security_event_report.txt"
)


def display_event_configuration():

    print("\n====================================")
    print(" SENTINELAI - EVENT CONFIGURATION")
    print("====================================")

    for key, value in EVENT_SETTINGS.items():
        print(f"{key}: {value}")

    print("\nConfiguration loaded successfully!")


if __name__ == "__main__":
    display_event_configuration()
