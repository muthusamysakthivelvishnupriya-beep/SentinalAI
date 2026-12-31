
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path("logs/ai_threat_history.json")


def analyze_history():

    if not LOG_FILE.exists():
        print("AI threat history not found!")
        return

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Unable to read AI threat history!")
        return

    if not isinstance(history, list):
        print("Invalid AI threat history format!")
        return

    if not history:
        print("No AI threat records available!")
        return

    severity_counts = Counter(
        record.get("severity", "UNKNOWN")
        for record in history
    )

    attack_count = sum(
        1 for record in history
        if record.get("prediction") == "SIMULATED ATTACK PATTERN"
    )

    normal_count = sum(
        1 for record in history
        if record.get("prediction") == "NORMAL LOGIN PATTERN"
    )

    average_probability = sum(
        float(record.get("attack_probability", 0))
        for record in history
    ) / len(history)

    print("\n====================================")
    print(" SENTINELAI AI THREAT HISTORY")
    print("====================================")

    print(f"Total Predictions: {len(history)}")
    print(f"Attack Predictions: {attack_count}")
    print(f"Normal Predictions: {normal_count}")
    print(f"Average Attack Probability: {average_probability:.2f}%")

    print("\nSeverity Distribution:")

    for severity, count in severity_counts.items():
        print(f"{severity}: {count}")

    print("====================================")


if __name__ == "__main__":
    analyze_history()
