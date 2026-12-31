
import json
from pathlib import Path
from datetime import datetime

from login_behavior_risk_scoring import (
    calculate_login_behavior_risk
)

HISTORY_FILE = Path("logs/login_activity_history.json")


def save_login_activity_history():

    print("\n======================================")
    print(" SENTINELAI - LOGIN ACTIVITY HISTORY")
    print("======================================")

    records = calculate_login_behavior_risk()

    if not records:
        print("No login activity available!")
        return

    HISTORY_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    history = []

    if HISTORY_FILE.exists():

        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    snapshot = {
        "timestamp": datetime.now().isoformat(),
        "total_ip_addresses": len(records),
        "login_records": records
    }

    history.append(snapshot)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print("\nLogin history saved successfully!")
    print("Total IP addresses:", len(records))
    print("Total history snapshots:", len(history))
    print("Saved at:", HISTORY_FILE)


if __name__ == "__main__":
    save_login_activity_history()
