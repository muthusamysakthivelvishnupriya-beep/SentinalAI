
import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIR = PROJECT_ROOT / "dashboard"

sys.path.insert(0, str(DASHBOARD_DIR))

from security_event_analyzer import analyze_security_events
from security_visualization_statistics import calculate_visualization_statistics

print("\n===== SENTINELAI VISUALIZATION TEST =====")

results = {}

tests = {
    "Security Event Analyzer": analyze_security_events,
    "Visualization Statistics": calculate_visualization_statistics
}

for name, function in tests.items():
    try:
        output = function()

        if not isinstance(output, dict):
            raise ValueError("Unexpected output format")

        results[name] = "PASS"

    except Exception as error:
        results[name] = "FAIL"
        print(f"{name} Error: {error}")

report = PROJECT_ROOT / "reports" / "security_visualization_report.txt"

results["Visualization Report"] = (
    "PASS" if report.exists() else "FAIL"
)

chart_files = [
    "security_event_timeline.png",
    "security_risk_comparison.png",
    "threat_severity_chart.png"
]

for chart in chart_files:
    results[chart] = (
        "PASS" if (PROJECT_ROOT / "reports" / chart).exists()
        else "NOT GENERATED"
    )

for name, status in results.items():
    print(f"{name}: {status}")

output_file = PROJECT_ROOT / "logs" / "security_visualization_test_results.json"
output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\nTest results saved:", output_file)
