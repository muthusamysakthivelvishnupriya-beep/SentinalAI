
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ALERT_FILE = PROJECT_ROOT / "logs" / "automated_threat_alerts.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "email_notification_preview.json"


def generate_email_previews():
    if not ALERT_FILE.exists():
        print("Threat alert file not found:", ALERT_FILE)
        return

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            alerts = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alerts:", error)
        return

    if isinstance(alerts, dict):
        alerts = alerts.get("alerts", [])

    if not isinstance(alerts, list):
        print("Invalid alert data format.")
        return

    previews = []

    for alert in alerts:
        if not isinstance(alert, dict):
            continue

        severity = str(alert.get("severity", "UNKNOWN")).upper()

        if severity not in ["HIGH", "CRITICAL"]:
            continue

        ip = alert.get("ip_address", "Unknown")
        score = alert.get("threat_score", 0)

        previews.append({
            "recipient": "admin@example.com",
            "subject": f"[{severity}] SentinelAI Security Alert",
            "message": (
                f"A {severity} threat was detected.\n"
                f"IP Address: {ip}\n"
                f"Threat Score: {score}\n"
                "Please investigate this security event."
            ),
            "status": "PREVIEW_ONLY"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(previews, file, indent=4)

    print("Email notification previews generated.")
    print("Preview count:", len(previews))
    print("Saved to:", OUTPUT_FILE)
    print("Note: No real emails were sent.")


if __name__ == "__main__":
    generate_email_previews()
