import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

FILES_TO_CHECK = [
    "final_project_structure_report.json",
    "combined_diagnostics_summary.json",
    "json_integrity_report.json",
    "duplicate_json_record_report.json",
    "json_file_size_report.json",
    "empty_json_file_report.json",
    "python_file_size_report.json",
]

report_results = []
loaded_reports = 0
missing_reports = 0
error_reports = 0

for filename in FILES_TO_CHECK:
    file_path = REPORT_DIR / filename

    if not file_path.exists():
        status = "MISSING"
        missing_reports += 1

    else:
        try:
            with file_path.open("r", encoding="utf-8") as file:
                json.load(file)

            status = "VALID_JSON"
            loaded_reports += 1

        except (json.JSONDecodeError, OSError) as error:
            status = "ERROR"
            error_reports += 1

    report_results.append({
        "report": filename,
        "status": status
    })

final_report = {
    "project": "SentinelAI",
    "generated_at": datetime.now().isoformat(),
    "reports_checked": len(FILES_TO_CHECK),
    "valid_reports": loaded_reports,
    "missing_reports": missing_reports,
    "error_reports": error_reports,
    "results": report_results,
    "overall_status": (
        "REPORTS_AVAILABLE"
        if missing_reports == 0 and error_reports == 0
        else "REVIEW_REQUIRED"
    )
}

output_file = REPORT_DIR / "final_project_status_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(final_report, file, indent=4)

print("\nSENTINELAI FINAL PROJECT STATUS")
print("=" * 40)

for item in report_results:
    print(f"{item['report']} : {item['status']}")

print("=" * 40)
print(f"Valid reports: {loaded_reports}")
print(f"Missing reports: {missing_reports}")
print(f"Error reports: {error_reports}")
print(f"Overall status: {final_report['overall_status']}")
print(f"Saved: {output_file}")