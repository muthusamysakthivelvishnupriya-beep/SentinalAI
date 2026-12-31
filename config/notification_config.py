
# SentinelAI Notification Configuration

from pathlib import Path

# Notification settings
NOTIFICATION_SETTINGS = {

    "system_name": "SentinelAI",

    "notifications_enabled": True,

    "email_notifications_enabled": False,

    "console_notifications_enabled": True,

    "save_notification_history": True,

    "minimum_alert_level": "MEDIUM",

    "supported_levels": [
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ]
}

# Notification storage paths
NOTIFICATION_DIRECTORY = Path("logs")

NOTIFICATION_HISTORY_FILE = (
    NOTIFICATION_DIRECTORY / "notification_history.json"
)

NOTIFICATION_REPORT_FILE = (
    Path("reports") / "notification_report.txt"
)


def display_notification_config():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION SETTINGS")
    print("======================================")

    for setting, value in NOTIFICATION_SETTINGS.items():

        print(f"{setting}: {value}")

    print("\nNotification configuration loaded successfully!")


if __name__ == "__main__":
    display_notification_config()
