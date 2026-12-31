import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

SEARCH_DIRS = [
    PROJECT_ROOT / "logs",
    PROJECT_ROOT / "data",
    PROJECT_ROOT / "reports",
]

results = []

for directory in SEARCH_DIRS:
    if not directory.exists():
        continue

    for file_path in directory.rglob("*.json"):
        try:
            size = file_path.stat().st_size

            if size == 0:
                status = "EMPTY_FILE"
                details = "File contains no data"
            else:
                with file_path.open("r", encoding="utf-8") as file:
                    data = json.load(file)

                if data is None or data == [] or data == {}:
                    status = "EMPTY_DATA"
                    details = "Valid JSON but contains no records"
                else:
                    status = "HAS_DATA"
                    details = "JSON data found"

            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "status": status,
                "details": details
            })

        except json.JSONDecodeError as error:
            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "status": "INVALID_JSON",
                "details": str(error)
            })

        except OSError as error:
            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "status": "READ_ERROR",
                "details": str(error)
            })

report = {
    "checked_at": datetime.now().isoformat(),
    "files_checked": len(results),
    "empty_files": sum(
        item["status"] in ("EMPTY_FILE", "EMPTY_DATA")
        for item in results
    ),
    "results": results
}

output_file = REPORT_DIR / "empty_json_file_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("EMPTY JSON FILE DETECTOR")
print("------------------------")
print(f"Files checked: {len(results)}")

for item in results:
    print(f"{item['file']} : {item['status']}")

print("------------------------")
print(f"Empty files: {report['empty_files']}")
print(f"Report saved: {output_file}")