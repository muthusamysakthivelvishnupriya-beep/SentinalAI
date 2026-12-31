
import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.notification_config import NOTIFICATION_SETTINGS

ALERT_FILE = PROJECT_ROOT / "logs" / "advanced_login_alerts.json"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "email_notification_preview.txt"


def format_email_notifications():

    print("\n======================================")
    print(" SENTINELAI - EMAIL NOTIFICATION FORMATTER")
    print("======================================")

    if not NOTIFICATION_SETTINGS["notifications_enabled"]:
        print("Notifications are disabled!")
        return

    if not ALERT_FILE.exists():
        print("Threat alert file not found!")
        return

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alerts:", error)
        return

    if not isinstance(alerts, list):
        print("Invalid alert file format!")
        return

    minimum_level = NOTIFICATION_SETTINGS["minimum_alert_level"]

    priority = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
        "CRITICAL": 4
    }

    if minimum_level not in priority:
        print("Invalid minimum alert level!")
        return

    email_messages = []

    for alert in alerts:

        if not isinstance(alert, dict):
            continue

        risk_level = str(alert.get("risk_level", "")).upper()

        if risk_level not in priority:
            continue

        if priority[risk_level] < priority[minimum_level]:
            continue

        ip = alert.get("ip_address", "Unknown")
        score = alert.get("risk_score", 0)
        message = alert.get(
            "message",
            "Suspicious activity detected"
        )

        subject = f"[SentinelAI] {risk_level} Security Alert"

        body = f"""
SENTINELAI SECURITY NOTIFICATION
================================

Security Alert: {risk_level}

IP Address: {ip}
Risk Score: {score}/100

Description:
{message}

Generated Time: {datetime.now().isoformat()}

Recommended Action:
Review the related security logs and investigate the activity.

================================
This is an automated notification preview.
"""

        email_messages.append({
            "subject": subject,
            "body": body
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        if email_messages:

            for index, email in enumerate(email_messages, start=1):

                file.write(f"EMAIL NOTIFICATION {index}\n")
                file.write(email["subject"] + "\n")
                file.write(email["body"])
                file.write("\n" + "=" * 50 + "\n\n")

        else:
            file.write("No matching email notifications available.\n")

    print("\nEmail previews generated:", len(email_messages))
    print("Saved at:", OUTPUT_FILE)
    print("\nEmail notification formatting completed!")


if __name__ == "__main__":
    format_email_notifications()
