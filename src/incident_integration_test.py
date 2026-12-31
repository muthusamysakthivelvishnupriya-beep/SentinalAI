
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

EVENT_FILE = PROJECT_ROOT / "logs" / "managed_security_events.json"
CLASSIFIED_FILE = PROJECT_ROOT / "logs" / "classified_security_events.json"
CORRELATED_FILE = PROJECT_ROOT / "logs" / "correlated_security_events.json"
INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
PRIORITY_FILE = PROJECT_ROOT / "logs" / "prioritized_incidents.json"
STATISTICS_FILE = PROJECT_ROOT / "logs" / "incident_statistics.json"

OUTPUT_FILE = PROJECT_ROOT / "logs" / "incident_integration_test.json"


def load_json(path):

    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


def run_incident_test():

    print("\n======================================")
    print(" SENTINELAI - INCIDENT INTEGRATION TEST")
    print("======================================")

    sources = {
        "Managed Security Events": EVENT_FILE,
        "Classified Security Events": CLASSIFIED_FILE,
        "Correlated Security Events": CORRELATED_FILE,
        "Security Incidents": INCIDENT_FILE,
        "Prioritized Incidents": PRIORITY_FILE,
        "Incident Statistics": STATISTICS_FILE
    }

    results = []
    loaded = {}

    for name, path in sources.items():

        data = load_json(path)
        valid = isinstance(data, (list, dict))

        results.append({
            "module": name,
            "status": "PASSED" if valid else "FAILED"
        })

        if valid:
            loaded[name] = data

        print(f"[{'PASSED' if valid else 'FAILED'}] {name}")

    incidents = loaded.get("Security Incidents", [])

    incident_count = (
        len(incidents)
        if isinstance(incidents, list)
        else len(incidents)
    )

    summary = {
        "test_name": "Security Incident Integration Test",
        "modules_passed": sum(
            item["status"] == "PASSED" for item in results
        ),
        "modules_failed": sum(
            item["status"] == "FAILED" for item in results
        ),
        "total_incidents": incident_count,
        "module_results": results
    }

    summary["overall_status"] = (
        "PASSED"
        if summary["modules_failed"] == 0
        else "NEEDS REVIEW"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nINCIDENT INTEGRATION SUMMARY")
    print("-" * 40)
    print("Modules passed:", summary["modules_passed"])
    print("Modules failed:", summary["modules_failed"])
    print("Total incidents:", incident_count)
    print("Overall status:", summary["overall_status"])
    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    run_incident_test()
