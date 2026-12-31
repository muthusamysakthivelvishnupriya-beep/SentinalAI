
import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.event_management_config import (
    EVENT_SETTINGS,
    SECURITY_EVENT_FILE
)

SOURCE_FILE = PROJECT_ROOT / "logs" / "advanced_login_alerts.json"


def collect_security_events():

    print("\n======================================")
    print(" SENTINELAI - SECURITY EVENT COLLECTOR")
    print("======================================")

    if not EVENT_SETTINGS["event_management_enabled"]:
        print("Event management is disabled!")
        return

    if not SOURCE_FILE.exists():
        print("Source alert file not found!")
        return

    try:
        with open(SOURCE_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alerts:", error)
        return

    if not isinstance(alerts, list):
        print("Invalid alert file format!")
        return

    events = []

    for index, alert in enumerate(alerts, start=1):

        if not isinstance(alert, dict):
            continue

        risk_level = str(
            alert.get("risk_level", "LOW")
        ).upper()

        if risk_level not in EVENT_SETTINGS["supported_levels"]:
            continue

        event = {
            "event_id": f"SEV-{index:04d}",
            "ip_address": alert.get("ip_address", "Unknown"),
            "risk_level": risk_level,
            "risk_score": alert.get("risk_score", 0),
            "event_message": alert.get(
                "message", "Security event detected"
            ),
            "event_source": "Advanced Login Monitoring",
            "event_time": datetime.now().isoformat(
                timespec="seconds"
            ),
            "status": "OPEN"
        }

        events.append(event)

    SECURITY_EVENT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(SECURITY_EVENT_FILE, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print("\nSecurity event collection completed!")
    print("Total events collected:", len(events))
    print("Saved at:", SECURITY_EVENT_FILE)


if __name__ == "__main__":
    collect_security_events()
