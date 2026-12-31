import sys
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS = [
    "src/attack_scenario_generator.py",
    "src/attack_scenario_analyzer.py",
    "src/attack_severity_evaluator.py",
    "src/repeated_login_attack_tester.py",
    "src/suspicious_activity_scenario_tester.py",
    "src/attack_detection_comparison.py"
]

OUTPUT_FILES = [
    "data/attack_test_scenarios.json",
    "reports/attack_scenario_analysis.json",
    "reports/attack_severity_evaluation.json",
    "reports/repeated_login_test_results.json",
    "reports/suspicious_activity_test_results.json",
    "reports/attack_detection_comparison.json"
]

print("=" * 55)
print("SENTINELAI ATTACK SCENARIO INTEGRATION TEST")
print("=" * 55)

failed = []

for script in SCRIPTS:
    path = PROJECT_ROOT / script
    print(f"\nRunning: {script}")

    result = subprocess.run(
        [sys.executable, str(path)],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("[PASSED] Script executed")
    else:
        print("[FAILED] Script execution")
        print(result.stderr)
        failed.append(script)

print("\nChecking generated files:")

for filename in OUTPUT_FILES:
    path = PROJECT_ROOT / filename

    if path.is_file() and path.stat().st_size > 0:
        print(f"[FOUND] {filename}")
    else:
        print(f"[MISSING] {filename}")
        failed.append(filename)

print("\n" + "=" * 55)

if failed:
    print("INTEGRATION TEST: FAILED")
    for item in failed:
        print("-", item)
else:
    print("INTEGRATION TEST: ALL CHECKS PASSED")

print("=" * 55)