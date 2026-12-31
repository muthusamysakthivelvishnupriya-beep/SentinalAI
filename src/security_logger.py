
import json
from pathlib import Path
from datetime import datetime

ALERT_FILE = Path("logs/security_alerts.json")
SECURITY_LOG = Path("logs/security_events.log")


def record_security_events():

    if not ALERT_FILE.exists():
        print("Alert file not found!")
        return

    with open(ALERT_FILE, "r", encoding="utf-8") as file:
        alerts = json.load(file)

    SECURITY_LOG.parent.mkdir(parents=True, exist_ok=True)

    with open(SECURITY_LOG, "a", encoding="utf-8") as file:

        for alert in alerts:

            log_entry = (
                f"{datetime.now().isoformat()} | "
                f"SEVERITY: {alert['severity']} | "
                f"IP: {alert['ip_address']} | "
                f"FAILED ATTEMPTS: {alert['failed_attempts']} | "
                f"MESSAGE: {alert['message']}\n"
            )

            file.write(log_entry)

    print("=" * 45)
    print("SENTINELAI SECURITY LOGGER")
    print("=" * 45)
    print("Recorded Alerts:", len(alerts))
    print("Security Log:", SECURITY_LOG)
    print("Logging completed successfully!")
    print("=" * 45)


if __name__ == "__main__":
    record_security_events()
