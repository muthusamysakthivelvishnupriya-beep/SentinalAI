
import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.notification_config import NOTIFICATION_SETTINGS
from threat_notification_engine import generate_threat_notifications

HISTORY_FILE = PROJECT_ROOT / "logs" / "notification_history.json"


def save_notification_history():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION HISTORY")
    print("======================================")

    if not NOTIFICATION_SETTINGS["save_notification_history"]:
        print("Notification history saving is disabled.")
        return

    notifications = generate_threat_notifications()

    if notifications is None:
        notifications = []

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    history = []

    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    entry = {
        "recorded_at": datetime.now().isoformat(timespec="seconds"),
        "notification_count": len(notifications),
        "notifications": notifications
    }

    history.append(entry)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print("\nNotification history saved successfully!")
    print("Notifications recorded:", len(notifications))
    print("Total history entries:", len(history))
    print("Saved at:", HISTORY_FILE)


if __name__ == "__main__":
    save_notification_history()
