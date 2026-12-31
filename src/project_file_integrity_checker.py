from pathlib import Path
import json
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

REQUIRED_FILES = [
    "src/python_code_diagnostics.py",
    "src/json_data_integrity_checker.py",
    "config/project_diagnostics_config.py",
    "config/attack_scenario_config.py",
    "dashboard/app.py",
]

results = []

for file_name in REQUIRED_FILES:
    file_path = PROJECT_ROOT / file_name

    results.append({
        "file": file_name,
        "status": "FOUND" if file_path.is_file() else "MISSING"
    })

missing_count = sum(
    item["status"] == "MISSING" for item in results
)

report = {
    "checked_at": datetime.now().isoformat(),
    "total_files_checked": len(results),
    "missing_files": missing_count,
    "results": results
}

output_file = REPORT_DIR / "project_file_integrity_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("PROJECT FILE INTEGRITY CHECK")
print("-----------------------------")

for item in results:
    print(f"{item['file']} : {item['status']}")

print("-----------------------------")
print(f"Missing files: {missing_count}")
print(f"Report saved: {output_file}")