
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def analyze_security_events():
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

    risk_counts = Counter()
    status_counts = Counter()

    for event in events:
        if not isinstance(event, dict):
            continue

        risk = str(event.get("risk_level", "UNKNOWN")).upper()
        status = str(event.get("status", "UNKNOWN")).upper()

        risk_counts[risk] += 1
        status_counts[status] += 1

    results = {
        "total_events": len(events),
        "risk_distribution": dict(risk_counts),
        "status_distribution": dict(status_counts)
    }

    print("\n===== SECURITY EVENT ANALYSIS =====")
    print("Total Events:", results["total_events"])
    print("Risk Distribution:", results["risk_distribution"])
    print("Status Distribution:", results["status_distribution"])

    return results


if __name__ == "__main__":
    analyze_security_events()
