
import json
from pathlib import Path
from datetime import datetime, timezone

LOG_FILE = Path("logs/ai_threat_history.json")


def save_ai_threat(result, login_data):

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "failed_attempts": login_data["failed_attempts"],
        "login_hour": login_data["login_hour"],
        "unique_ips": login_data["unique_ips"],
        "login_frequency": login_data["login_frequency"],
        "prediction": result["prediction"],
        "attack_probability": result["attack_probability"],
        "severity": result["severity"]
    }

    history = []

    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    history.append(record)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print("\nAI threat record saved successfully!")
    print(f"Location: {LOG_FILE}")

    return record


if __name__ == "__main__":

    from ai_security_engine import analyze_login

    login_data = {
        "failed_attempts": 10,
        "login_hour": 2,
        "unique_ips": 5,
        "login_frequency": 20
    }

    result = analyze_login(**login_data)

    if result is not None:
        save_ai_threat(result, login_data)
