import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "attack_test_scenarios.json"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "attack_severity_evaluation.json"

SEVERITY_SCORES = {
    "LOW": 20,
    "MEDIUM": 45,
    "HIGH": 75,
    "CRITICAL": 95
}


def evaluate_scenarios():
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

        severity = str(
            scenario.get("severity", "UNKNOWN")
        ).upper()

        score = SEVERITY_SCORES.get(severity, 0)

        results.append({
            "scenario_id": scenario.get("scenario_id", "UNKNOWN"),
            "scenario_name": scenario.get("name", "UNKNOWN"),
            "severity": severity,
            "evaluation_score": score,
            "evaluation_status": (
                "SCORED" if severity in SEVERITY_SCORES else "UNKNOWN"
            )
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("=" * 50)
    print("SENTINELAI ATTACK SEVERITY EVALUATOR")
    print("=" * 50)

    for result in results:
        print(
            result["scenario_id"],
            "|",
            result["severity"],
            "| Score:",
            result["evaluation_score"]
        )

    print("\nEvaluation report saved:", OUTPUT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    evaluate_scenarios()