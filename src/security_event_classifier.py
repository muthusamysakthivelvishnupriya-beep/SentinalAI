
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

EVENT_FILE = PROJECT_ROOT / "logs" / "managed_security_events.json"
CLASSIFIED_FILE = PROJECT_ROOT / "logs" / "classified_security_events.json"


EVENT_CATEGORIES = {
    "CRITICAL": "Critical Security Incident",
    "HIGH": "High Risk Security Event",
    "MEDIUM": "Suspicious Security Activity",
    "LOW": "Low Risk Security Activity"
}


def classify_security_events():

    print("\n======================================")
    print(" SENTINELAI - EVENT CLASSIFIER")
    print("======================================")

    if not EVENT_FILE.exists():
        print("Security event file not found!")
        return

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read events:", error)
        return

    if not isinstance(events, list):
        print("Invalid event file format!")
        return

    classified_events = []

    for event in events:

        if not isinstance(event, dict):
            continue

        risk_level = str(
            event.get("risk_level", "LOW")
        ).upper()

        category = EVENT_CATEGORIES.get(
            risk_level,
            "Uncategorized Security Event"
        )

        classified_event = event.copy()

        classified_event["event_category"] = category
        classified_event["investigation_required"] = (
            risk_level in ["HIGH", "CRITICAL"]
        )

        classified_events.append(classified_event)

    CLASSIFIED_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(CLASSIFIED_FILE, "w", encoding="utf-8") as file:
        json.dump(classified_events, file, indent=4)

    print("\nEVENT CLASSIFICATION RESULTS")
    print("-" * 40)

    for event in classified_events:
        print(
            event.get("event_id"),
            "|",
            event.get("risk_level"),
            "|",
            event.get("event_category")
        )

    print("\nTotal classified events:", len(classified_events))
    print("Saved at:", CLASSIFIED_FILE)


if __name__ == "__main__":
    classify_security_events()
