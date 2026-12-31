
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "threat_pattern_results.json"


def detect_threat_patterns():
    if not INCIDENT_FILE.exists():
        print("Security incident file not found:", INCIDENT_FILE)
        return

    try:
        with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
            incidents = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read incident file:", error)
        return

    if isinstance(incidents, dict):
        incidents = incidents.get("incidents", [])

    if not isinstance(incidents, list):
        print("Invalid incident data format.")
        return

    event_counts = Counter()
    severity_counts = Counter()

    for incident in incidents:
        if not isinstance(incident, dict):
            continue

        event = (
            incident.get("event_type")
            or incident.get("event")
            or "Unknown Event"
        )

        severity = str(incident.get("severity", "UNKNOWN")).upper()

        event_counts[str(event)] += 1
        severity_counts[severity] += 1

    results = {
        "total_incidents": len(incidents),
        "common_event_patterns": [
            {"event": event, "count": count}
            for event, count in event_counts.most_common()
        ],
        "severity_patterns": dict(severity_counts)
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("Threat pattern detection completed.")
    print("Total incidents:", len(incidents))
    print("Event patterns found:", len(event_counts))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    detect_threat_patterns()
