
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "prioritized_incidents.json"

PRIORITY_RULES = {
    "CRITICAL": {
        "priority": 1,
        "action": "IMMEDIATE INVESTIGATION"
    },
    "HIGH": {
        "priority": 2,
        "action": "URGENT INVESTIGATION"
    },
    "MEDIUM": {
        "priority": 3,
        "action": "SCHEDULED INVESTIGATION"
    },
    "LOW": {
        "priority": 4,
        "action": "ROUTINE MONITORING"
    }
}


def manage_incident_priority():

    print("\n======================================")
    print(" SENTINELAI - INCIDENT PRIORITY MANAGER")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Incident file not found!")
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

    prioritized = []

    for incident in incidents:

        if not isinstance(incident, dict):
            continue

        risk_level = str(
            incident.get("risk_level", "LOW")
        ).upper()

        rules = PRIORITY_RULES.get(risk_level)

        if rules is None:
            continue

        priority = rules["priority"]

        related_count = incident.get(
            "related_event_count", 0
        )

        if not isinstance(related_count, int):
            related_count = 0

        # Increase urgency for incidents with many related events.
        if related_count >= 5 and priority > 1:
            priority -= 1

        incident_record = incident.copy()

        incident_record["priority_number"] = priority
        incident_record["recommended_action"] = rules["action"]

        prioritized.append(incident_record)

    prioritized.sort(
        key=lambda item: item["priority_number"]
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(prioritized, file, indent=4)

    print("\nPRIORITIZED INCIDENTS")
    print("-" * 40)

    for incident in prioritized:
        print("\nIncident:", incident["incident_id"])
        print("Risk:", incident["risk_level"])
        print("Priority:", incident["priority_number"])
        print("Action:", incident["recommended_action"])

    print("\nTotal prioritized incidents:", len(prioritized))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    manage_incident_priority()
