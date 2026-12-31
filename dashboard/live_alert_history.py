import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
ALERT_FILE = PROJECT_ROOT / "logs" / "live_alert_history.json"

DANGEROUS_LEVELS = {"HIGH", "CRITICAL"}


def load_json(file_path):
    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("incidents", [])

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error reading {file_path.name}: {error}")

    return []


def save_alert_history():
    incidents = load_json(LOG_FILE)
    existing_alerts = load_json(ALERT_FILE)

    known_ids = {
        str(alert.get("alert_id"))
        for alert in existing_alerts
        if isinstance(alert, dict) and alert.get("alert_id")
    }

    new_alerts = []

    for index, incident in enumerate(incidents):
        if not isinstance(incident, dict):
            continue

        severity = str(
            incident.get("severity", "")
        ).upper()

        if severity not in DANGEROUS_LEVELS:
            continue

        alert_id = (
            f"{incident.get('timestamp', 'unknown')}"
            f"|{incident.get('ip_address', incident.get('ip', 'unknown'))}"
            f"|{index}"
        )

        if alert_id in known_ids:
            continue

        new_alerts.append({
            "alert_id": alert_id,
            "severity": severity,
            "ip_address": incident.get(
                "ip_address",
                incident.get("ip", "Unknown")
            ),
            "message": incident.get("message", "No message"),
            "event_timestamp": incident.get("timestamp", "Unknown"),
            "recorded_at": datetime.now(timezone.utc).isoformat()
        })

        known_ids.add(alert_id)

    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)

    existing_alerts.extend(new_alerts)

    with open(ALERT_FILE, "w", encoding="utf-8") as file:
        json.dump(existing_alerts, file, indent=4)

    print("===== LIVE ALERT HISTORY =====")
    print(f"Existing alerts: {len(existing_alerts) - len(new_alerts)}")
    print(f"New alerts saved: {len(new_alerts)}")
    print(f"Total alert history: {len(existing_alerts)}")
    print(f"Saved to: {ALERT_FILE}")


if __name__ == "__main__":
    save_alert_history()