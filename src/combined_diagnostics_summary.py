import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

REPORT_FILES = {
    "python_code_diagnostics": "python_code_diagnostics.json",
    "json_integrity": "json_integrity_report.json",
    "project_file_integrity": "project_file_integrity_report.json",
    "duplicate_records": "duplicate_json_record_report.json",
    "json_file_sizes": "json_file_size_report.json",
    "empty_json_files": "empty_json_file_report.json",
    "python_file_sizes": "python_file_size_report.json",
}

summary = {
    "generated_at": datetime.now().isoformat(),
    "project": "SentinelAI",
    "reports": {},
    "missing_reports": []
}

for report_name, filename in REPORT_FILES.items():
    report_path = REPORT_DIR / filename

    if not report_path.exists():
        summary["missing_reports"].append(filename)
        summary["reports"][report_name] = {
            "status": "REPORT_NOT_FOUND"
        }
        continue

    try:
        with report_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        summary["reports"][report_name] = {
            "status": "LOADED",
            "data": data
        }

    except (json.JSONDecodeError, OSError) as error:
        summary["reports"][report_name] = {
            "status": "READ_ERROR",
            "error": str(error)
        }

output_file = REPORT_DIR / "combined_diagnostics_summary.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)

print("SENTINELAI COMBINED DIAGNOSTICS")
print("--------------------------------")

for name, report in summary["reports"].items():
    print(f"{name}: {report['status']}")

print("--------------------------------")
print(f"Missing reports: {len(summary['missing_reports'])}")
print(f"Summary saved: {output_file}")