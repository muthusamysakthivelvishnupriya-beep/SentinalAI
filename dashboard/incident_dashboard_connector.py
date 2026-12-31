import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
PRIORITY_FILE = PROJECT_ROOT / "logs" / "prioritized_incidents.json"


def load_json_file(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print("Data loading error:", error)
        return []


def get_incident_dashboard_data():

    incidents = load_json_file(INCIDENT_FILE)
    priorities = load_json_file(PRIORITY_FILE)

    incidents = [
        item for item in incidents
        if isinstance(item, dict)
    ]

    priorities = [
        item for item in priorities
        if isinstance(item, dict)
    ]

    risk_distribution = Counter()
    status_distribution = Counter()
    priority_distribution = Counter()

    for incident in incidents:

        risk = str(
            incident.get("risk_level", "UNKNOWN")
        ).upper()

        status = str(
            incident.get("status", "UNKNOWN")
        ).upper()

        risk_distribution[risk] += 1
        status_distribution[status] += 1

    for item in priorities:

        priority = str(
            item.get("priority", item.get("priority_level", "UNKNOWN"))
        ).upper()

        priority_distribution[priority] += 1

    open_incidents = sum(
        1 for item in incidents
        if str(item.get("status", "OPEN")).upper() == "OPEN"
    )

    return {
        "total_incidents": len(incidents),
        "open_incidents": open_incidents,
        "priority_records": len(priorities),
        "risk_distribution": dict(risk_distribution),
        "status_distribution": dict(status_distribution),
        "priority_distribution": dict(priority_distribution),
        "incidents": incidents,
        "prioritized_incidents": priorities,
        "data_status": "AVAILABLE" if incidents else "NO DATA"
    }


def display_incident_dashboard_data():

    data = get_incident_dashboard_data()

    print("\n============================================")
    print(" SENTINELAI - INCIDENT DASHBOARD CONNECTOR")
    print("============================================")

    print("Data Status:", data["data_status"])
    print("Total Incidents:", data["total_incidents"])
    print("Open Incidents:", data["open_incidents"])
    print("Priority Records:", data["priority_records"])

    print("\nRISK DISTRIBUTION")

    for level, count in data["risk_distribution"].items():
        print(level, ":", count)

    print("\nSTATUS DISTRIBUTION")

    for status, count in data["status_distribution"].items():
        print(status, ":", count)

    print("\nPRIORITY DISTRIBUTION")

    for priority, count in data["priority_distribution"].items():
        print(priority, ":", count)

    print("\nIncident dashboard data loaded successfully!")


if __name__ == "__main__":
    display_incident_dashboard_data()