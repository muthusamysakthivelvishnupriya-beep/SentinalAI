
import json
from pathlib import Path
from datetime import datetime

from login_behavior_risk_scoring import (
    calculate_login_behavior_risk
)

OUTPUT_FILE = Path("logs/advanced_login_alerts.json")


def generate_advanced_login_alerts():

    print("\n======================================")
    print(" SENTINELAI - ADVANCED LOGIN ALERTS")
    print("======================================")

    # Recalculate risk scores from login records
    records = calculate_login_behavior_risk()

    if not records:
        print("No login risk records available!")
        return

    alerts = []

    for record in records:

        if record["risk_level"] in ["HIGH", "CRITICAL"]:

            alerts.append({
                "ip_address": record["ip_address"],
                "risk_score": record["risk_score"],
                "risk_level": record["risk_level"],
                "message": "Suspicious login behaviour detected",
                "timestamp": datetime.now().isoformat()
            })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(alerts, file, indent=4)

    print("\nTotal Alerts Generated:", len(alerts))
    print("Alert file saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_advanced_login_alerts()
