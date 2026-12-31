
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "prioritized_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "incident_statistics.json"


def generate_incident_statistics():

    print("\n======================================")
    print(" SENTINELAI - INCIDENT STATISTICS")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Prioritized incident file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            incidents = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read incidents:", error)
        return

    if not isinstance(incidents, list):
        print("Invalid incident file format!")
        return

    valid_incidents = [
        incident for incident in incidents
        if isinstance(incident, dict)
    ]

    risk_counts = Counter(
        str(item.get("risk_level", "UNKNOWN")).upper()
        for item in valid_incidents
    )

    priority_counts = Counter(
        str(item.get("priority_number", "UNKNOWN"))
        for item in valid_incidents
    )

    status_counts = Counter(
        str(item.get("incident_status", "UNKNOWN")).upper()
        for item in valid_incidents
    )

    statistics = {
        "total_incidents": len(valid_incidents),
        "open_incidents": status_counts.get("OPEN", 0),
        "risk_distribution": dict(risk_counts),
        "priority_distribution": dict(priority_counts),
        "status_distribution": dict(status_counts)
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(statistics, file, indent=4)

    print("\nINCIDENT STATISTICS")
    print("-" * 40)

    print("Total incidents:", statistics["total_incidents"])
    print("Open incidents:", statistics["open_incidents"])

    print("\nRisk Distribution:")
    for level, count in risk_counts.items():
        print(f"{level}: {count}")

    print("\nPriority Distribution:")
    for priority, count in priority_counts.items():
        print(f"Priority {priority}: {count}")

    print("\nStatus Distribution:")
    for status, count in status_counts.items():
        print(f"{status}: {count}")

    print("\nStatistics saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_incident_statistics()
