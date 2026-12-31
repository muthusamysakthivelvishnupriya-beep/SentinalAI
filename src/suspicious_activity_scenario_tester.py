import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "attack_test_scenarios.json"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "suspicious_activity_test_results.json"

SUSPICIOUS_EVENT_TYPES = {
    "suspicious_activity",
    "unauthorized_access",
    "malware_activity",
    "brute_force"
}

def test_suspicious_activity():
    if not INPUT_FILE.exists():
        print("ERROR: Scenario file not found.")
        print("Run attack_scenario_generator.py first.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        scenarios = json.load(file)

    if not isinstance(scenarios, list):
        print("ERROR: Invalid scenario data.")
        return

    results = []

    for scenario in scenarios:
        if not isinstance(scenario, dict):
            continue

        event_type = str(
            scenario.get("event_type", "")
        ).lower()

        severity = str(
            scenario.get("severity", "UNKNOWN")
        ).upper()

        detected = (
            event_type in SUSPICIOUS_EVENT_TYPES
            and severity in {"HIGH", "CRITICAL"}
        )

        results.append({
            "scenario_id": scenario.get("scenario_id", "UNKNOWN"),
            "event_type": event_type,
            "severity": severity,
            "suspicious_activity_detected": detected,
            "test_status": "DETECTED" if detected else "NOT_DETECTED"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("=" * 50)
    print("SENTINELAI SUSPICIOUS ACTIVITY TEST")
    print("=" * 50)

    for result in results:
        print(
            result["scenario_id"],
            "|",
            result["severity"],
            "|",
            result["test_status"]
        )

    detected_count = sum(
        1 for result in results
        if result["suspicious_activity_detected"]
    )

    print("\nSuspicious scenarios detected:", detected_count)
    print("Results saved:", OUTPUT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    test_suspicious_activity()