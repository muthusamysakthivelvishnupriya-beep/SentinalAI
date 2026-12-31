import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "attack_test_scenarios.json"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "attack_scenario_analysis.json"


def analyze_scenarios():
    if not INPUT_FILE.exists():
        print("ERROR: Scenario file not found.")
        print("Run attack_scenario_generator.py first.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        scenarios = json.load(file)

    if not isinstance(scenarios, list):
        print("ERROR: Invalid scenario data format.")
        return

    severity_counts = Counter()
    event_counts = Counter()
    results = []

    for scenario in scenarios:
        if not isinstance(scenario, dict):
            continue

        severity = str(
            scenario.get("severity", "UNKNOWN")
        ).upper()

        event_type = str(
            scenario.get("event_type", "UNKNOWN")
        )

        severity_counts[severity] += 1
        event_counts[event_type] += 1

        results.append({
            "scenario_id": scenario.get("scenario_id", "UNKNOWN"),
            "scenario_name": scenario.get("name", "UNKNOWN"),
            "severity": severity,
            "event_type": event_type,
            "analysis_status": "ANALYZED"
        })

    report = {
        "total_scenarios": len(results),
        "severity_distribution": dict(severity_counts),
        "event_type_distribution": dict(event_counts),
        "analysis_results": results
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("=" * 50)
    print("SENTINELAI ATTACK SCENARIO ANALYZER")
    print("=" * 50)
    print("Total scenarios:", len(results))
    print("Severity distribution:", dict(severity_counts))
    print("Event distribution:", dict(event_counts))
    print("Report saved:", OUTPUT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    analyze_scenarios()