
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def calculate_risk_percentages():
    if not EVENT_FILE.exists():
        print("Security incident file not found.")
        return {}

    with open(EVENT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        events = data.get("incidents", [])
    elif isinstance(data, list):
        events = data
    else:
        events = []

    if not isinstance(events, list):
        events = []

    events = [event for event in events if isinstance(event, dict)]

    risk_counts = Counter(
        str(event.get("risk_level", "UNKNOWN")).upper()
        for event in events
    )

    total = sum(risk_counts.values())

    percentages = {}

    for risk, count in risk_counts.items():
        percentages[risk] = round(
            (count / total) * 100, 2
        ) if total else 0

    print("\n===== SECURITY RISK PERCENTAGES =====")
    print("Total Events:", total)

    for risk, percentage in percentages.items():
        print(f"{risk}: {percentage}%")

    return percentages


if __name__ == "__main__":
    calculate_risk_percentages()
