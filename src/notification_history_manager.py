
import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

CRITICAL_FILE = PROJECT_ROOT / "logs" / "critical_threat_notifications.json"
HIGH_FILE = PROJECT_ROOT / "logs" / "high_risk_notifications.json"

HISTORY_FILE = PROJECT_ROOT / "logs" / "advanced_notification_history.json"


def load_notifications(path):
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read:", path.name, error)
        return []


def update_history():
    critical = load_notifications(CRITICAL_FILE)
    high = load_notifications(HIGH_FILE)

    notifications = critical + high

    history = []

    for index, notification in enumerate(notifications, start=1):
        history.append({
            "notification_id": index,
            "ip_address": notification.get("ip_address", "Unknown"),
            "priority": notification.get("priority", "UNKNOWN"),
            "message": notification.get("notification_message", ""),
            "status": notification.get("status", "GENERATED"),
            "recorded_at": datetime.now(timezone.utc).isoformat()
        })

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print("Notification history updated.")
    print("Total history records:", len(history))
    print("Saved to:", HISTORY_FILE)


if __name__ == "__main__":
    update_history()
