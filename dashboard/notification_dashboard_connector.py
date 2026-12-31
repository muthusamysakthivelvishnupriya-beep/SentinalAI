import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

HISTORY_FILE = PROJECT_ROOT / "logs" / "notification_history.json"
PRIORITY_FILE = PROJECT_ROOT / "logs" / "prioritized_notifications.json"
STATUS_FILE = PROJECT_ROOT / "logs" / "notification_status.json"


def load_json_file(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("Data loading error:", error)
        return []


def get_notification_dashboard_data():

    history = load_json_file(HISTORY_FILE)
    priorities = load_json_file(PRIORITY_FILE)
    statuses = load_json_file(STATUS_FILE)

    notifications = []

    # Extract notifications from history snapshots.
    for snapshot in history:

        if not isinstance(snapshot, dict):
            continue

        snapshot_notifications = snapshot.get("notifications", [])

        if isinstance(snapshot_notifications, list):
            notifications.extend(
                item for item in snapshot_notifications
                if isinstance(item, dict)
            )

    priorities = [
        item for item in priorities
        if isinstance(item, dict)
    ]

    statuses = [
        item for item in statuses
        if isinstance(item, dict)
    ]

    risk_distribution = Counter()
    status_distribution = Counter()
    priority_distribution = Counter()

    for notification in notifications:

        risk = str(
            notification.get("risk_level", "UNKNOWN")
        ).upper()

        risk_distribution[risk] += 1

    for item in statuses:

        status = str(
            item.get("status", "UNKNOWN")
        ).upper()

        status_distribution[status] += 1

    for item in priorities:

        priority = str(
            item.get("priority", item.get("priority_level", "UNKNOWN"))
        ).upper()

        priority_distribution[priority] += 1

    return {
        "history_snapshots": len(history),
        "total_notifications": len(notifications),
        "priority_records": len(priorities),
        "status_records": len(statuses),
        "risk_distribution": dict(risk_distribution),
        "status_distribution": dict(status_distribution),
        "priority_distribution": dict(priority_distribution),
        "notifications": notifications,
        "data_status": "AVAILABLE" if notifications else "NO DATA"
    }


def display_notification_dashboard_data():

    data = get_notification_dashboard_data()

    print("\n==============================================")
    print(" SENTINELAI - NOTIFICATION DASHBOARD CONNECTOR")
    print("==============================================")

    print("Data Status:", data["data_status"])
    print("History Snapshots:", data["history_snapshots"])
    print("Total Notifications:", data["total_notifications"])
    print("Priority Records:", data["priority_records"])
    print("Status Records:", data["status_records"])

    print("\nRISK DISTRIBUTION")

    for level, count in data["risk_distribution"].items():
        print(level, ":", count)

    print("\nSTATUS DISTRIBUTION")

    for status, count in data["status_distribution"].items():
        print(status, ":", count)

    print("\nPRIORITY DISTRIBUTION")

    for priority, count in data["priority_distribution"].items():
        print(priority, ":", count)

    print("\nNotification dashboard data loaded successfully!")


if __name__ == "__main__":
    display_notification_dashboard_data()