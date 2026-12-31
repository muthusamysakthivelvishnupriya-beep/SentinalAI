
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

required_files = {
    "AI Threat Scores": PROJECT_ROOT / "logs" / "final_ai_threat_scores.json",
    "Analytics Report": PROJECT_ROOT / "reports" / "threat_analytics_report.txt",
    "Analytics Test Results": PROJECT_ROOT / "logs" / "threat_analytics_test_results.json",
    "Statistics Engine": PROJECT_ROOT / "dashboard" / "threat_statistics_engine.py",
    "Interactive Dashboard": PROJECT_ROOT / "dashboard" / "interactive_threat_analytics.py"
}

print("\n===== SENTINELAI DAY 17 FINAL TEST =====")

all_passed = True

for name, path in required_files.items():
    exists = path.exists()
    print(f"{name}: {'PASS' if exists else 'FAIL'}")

    if not exists:
        all_passed = False

results_path = PROJECT_ROOT / "logs" / "threat_analytics_test_results.json"

if results_path.exists():
    try:
        with open(results_path, "r", encoding="utf-8") as file:
            test_results = json.load(file)

        failed_tests = [
            name for name, result in test_results.items()
            if result.get("status") != "PASS"
        ]

        if failed_tests:
            print("\nAnalytics module failures:")
            for name in failed_tests:
                print("-", name)
            all_passed = False
        else:
            print("\nAnalytics module results: PASS")

    except (json.JSONDecodeError, OSError) as error:
        print("\nTest results file error:", error)
        all_passed = False

print("\nFINAL STATUS:", "ALL CHECKS PASSED" if all_passed else "CHECKS NEED ATTENTION")
