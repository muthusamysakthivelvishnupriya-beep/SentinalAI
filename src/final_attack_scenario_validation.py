import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "config/attack_scenario_config.py",
    "src/attack_scenario_generator.py",
    "src/attack_scenario_analyzer.py",
    "src/attack_severity_evaluator.py",
    "src/repeated_login_attack_tester.py",
    "src/suspicious_activity_scenario_tester.py",
    "src/attack_detection_comparison.py",
    "src/attack_scenario_integration_test.py",
    "dashboard/attack_scenario_dashboard.py",
    "data/attack_test_scenarios.json",
    "reports/attack_scenario_analysis.json",
    "reports/attack_severity_evaluation.json",
    "reports/repeated_login_test_results.json",
    "reports/suspicious_activity_test_results.json",
    "reports/attack_detection_comparison.json"
]

print("=" * 60)
print("SENTINELAI - DAY 27 FINAL VALIDATION")
print("=" * 60)

passed = 0
failed = 0

for filename in REQUIRED_FILES:
    path = PROJECT_ROOT / filename

    if path.is_file() and path.stat().st_size > 0:
        print(f"[FOUND] {filename}")
        passed += 1
    else:
        print(f"[MISSING OR EMPTY] {filename}")
        failed += 1

print("\n" + "=" * 60)
print("Files found:", passed)
print("Files missing or empty:", failed)

scenario_file = PROJECT_ROOT / "data" / "attack_test_scenarios.json"

if scenario_file.exists():
    try:
        with open(scenario_file, "r", encoding="utf-8") as file:
            scenarios = json.load(file)

        print("Scenario records:", len(scenarios) if isinstance(scenarios, list) else 0)
    except (json.JSONDecodeError, OSError):
        print("Scenario JSON: INVALID")
        failed += 1

if failed == 0:
    print("VALIDATION RESULT: ALL REQUIRED FILES FOUND")
else:
    print("VALIDATION RESULT: CHECK REQUIRED FILES")

print("=" * 60)