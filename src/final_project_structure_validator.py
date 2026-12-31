import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

REQUIRED_DIRECTORIES = [
    "src",
    "config",
    "dashboard",
    "data",
    "logs",
    "reports",
    "documentation",
]

REQUIRED_FILES = [
    "dashboard/app.py",
    "src/python_code_diagnostics.py",
    "src/json_data_integrity_checker.py",
    "src/project_file_integrity_checker.py",
    "src/duplicate_json_record_detector.py",
    "src/json_file_size_monitor.py",
    "src/empty_json_file_detector.py",
    "src/python_file_size_analyzer.py",
    "src/combined_diagnostics_summary.py",
    "documentation/README.md",
]

directory_results = []
file_results = []

for directory in REQUIRED_DIRECTORIES:
    exists = (PROJECT_ROOT / directory).is_dir()

    directory_results.append({
        "directory": directory,
        "status": "FOUND" if exists else "MISSING"
    })

for filename in REQUIRED_FILES:
    exists = (PROJECT_ROOT / filename).is_file()

    file_results.append({
        "file": filename,
        "status": "FOUND" if exists else "MISSING"
    })

missing_directories = sum(
    item["status"] == "MISSING"
    for item in directory_results
)

missing_files = sum(
    item["status"] == "MISSING"
    for item in file_results
)

report = {
    "project": "SentinelAI",
    "checked_at": datetime.now().isoformat(),
    "directories": directory_results,
    "files": file_results,
    "summary": {
        "directories_checked": len(directory_results),
        "missing_directories": missing_directories,
        "files_checked": len(file_results),
        "missing_files": missing_files,
        "structure_status": (
            "COMPLETE"
            if missing_directories == 0 and missing_files == 0
            else "INCOMPLETE"
        )
    }
}

output_file = REPORT_DIR / "final_project_structure_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("\nSENTINELAI FINAL STRUCTURE VALIDATION")
print("=" * 45)

for item in directory_results:
    print(f"DIRECTORY: {item['directory']} - {item['status']}")

for item in file_results:
    print(f"FILE: {item['file']} - {item['status']}")

print("=" * 45)
print(f"Missing directories: {missing_directories}")
print(f"Missing files: {missing_files}")
print(f"Final status: {report['summary']['structure_status']}")
print(f"Report saved: {output_file}")