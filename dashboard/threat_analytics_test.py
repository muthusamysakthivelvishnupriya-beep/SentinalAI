
import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIR = PROJECT_ROOT / "dashboard"

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(DASHBOARD_DIR))

from ip_threat_analytics import analyze_ip_threats
from risk_distribution_analytics import generate_risk_distribution
from threat_trend_analyzer import analyze_threat_trends
from threat_risk_comparison import compare_threat_risks
from threat_statistics_engine import calculate_threat_statistics

results = {}

tests = {
    "IP Threat Analytics": analyze_ip_threats,
    "Risk Distribution": generate_risk_distribution,
    "Threat Trend Analysis": analyze_threat_trends,
    "Threat Risk Comparison": compare_threat_risks,
    "Threat Statistics": calculate_threat_statistics
}

for name, function in tests.items():
    try:
        output = function()

        if output is None:
            raise ValueError("Function returned None")

        results[name] = {
            "status": "PASS",
            "output_type": type(output).__name__
        }

    except Exception as error:
        results[name] = {
            "status": "FAIL",
            "error": str(error)
        }

report_path = PROJECT_ROOT / "reports" / "threat_analytics_report.txt"
results["Analytics Report"] = {
    "status": "PASS" if report_path.exists() else "FAIL"
}

output_path = PROJECT_ROOT / "logs" / "threat_analytics_test_results.json"
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\n===== SENTINELAI ANALYTICS TEST RESULTS =====")

for name, result in results.items():
    print(f"{name}: {result['status']}")
    if "error" in result:
        print("Error:", result["error"])

print("\nTest results saved to:", output_path)
