import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "attack_test_scenarios.json"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "repeated_login_test_results.json"

FAILED_LOGIN_THRESHOLD = 5


def test_repeated_logins():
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

        attempts = scenario.get("failed_attempts", 0)

        try:
            attempts = int(attempts)
        except (ValueError, TypeError):
            attempts = 0

        is_failed_login = event_type in {
            "failed_login",
            "login_failed"
        }

        detected = (
            is_failed_login
            and attempts >= FAILED_LOGIN_THRESHOLD
        )

        results.append({
            "scenario_id": scenario.get("scenario_id", "UNKNOWN"),
            "event_type": event_type,
            "failed_attempts": attempts,
            "threshold": FAILED_LOGIN_THRESHOLD,
            "repeated_login_detected": detected,
            "test_status": "DETECTED" if detected else "NOT_DETECTED"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("=" * 50)
    print("SENTINELAI REPEATED LOGIN ATTACK TEST")
    print("=" * 50)

    for result in results:
        print(
            result["scenario_id"],
            "| Attempts:",
            result["failed_attempts"],
            "|",
            result["test_status"]
        )

    detected_count = sum(
        1 for result in results
        if result["repeated_login_detected"]
    )

    print("\nDetected scenarios:", detected_count)
    print("Results saved:", OUTPUT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    test_repeated_logins()