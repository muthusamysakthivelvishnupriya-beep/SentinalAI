
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

print("\n===== SENTINELAI DAY 18 FINAL TEST =====")

required_files = {
    "Event Analyzer": PROJECT_ROOT / "dashboard" / "security_event_analyzer.py",
    "Timeline Visualizer": PROJECT_ROOT / "dashboard" / "security_event_timeline.py",
    "Risk Comparison": PROJECT_ROOT / "dashboard" / "security_risk_comparison_chart.py",
    "Interactive Dashboard": PROJECT_ROOT / "dashboard" / "security_event_dashboard.py",
    "Report Generator": PROJECT_ROOT / "reports" / "security_visualization_report.py",
    "Statistics Engine": PROJECT_ROOT / "dashboard" / "security_visualization_statistics.py",
    "Test Results": PROJECT_ROOT / "logs" / "security_visualization_test_results.json"
}

all_passed = True

for name, path in required_files.items():
    status = path.exists()
    print(f"{name}: {'PASS' if status else 'FAIL'}")
    if not status:
        all_passed = False

results_file = PROJECT_ROOT / "logs" / "security_visualization_test_results.json"

if results_file.exists():
    try:
        with open(results_file, "r", encoding="utf-8") as file:
            results = json.load(file)

        failed = [
            name for name, status in results.items()
            if status == "FAIL"
        ]

        if failed:
            print("\nFailed components:", ", ".join(failed))
            all_passed = False

    except (json.JSONDecodeError, OSError) as error:
        print("Test results could not be read:", error)
        all_passed = False

print("\nFINAL STATUS:", "ALL CHECKS PASSED" if all_passed else "SOME CHECKS NEED ATTENTION")
