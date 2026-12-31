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

MAX_FILE_SIZE_MB = 10

results = []

for directory in SEARCH_DIRS:
    if not directory.exists():
        continue

    for file_path in directory.rglob("*.json"):
        try:
            size_bytes = file_path.stat().st_size
            size_mb = round(size_bytes / (1024 * 1024), 4)

            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "size_bytes": size_bytes,
                "size_mb": size_mb,
                "status": (
                    "LARGE_FILE"
                    if size_mb > MAX_FILE_SIZE_MB
                    else "NORMAL"
                )
            })

        except OSError as error:
            results.append({
                "file": str(file_path),
                "status": "READ_ERROR",
                "error": str(error)
            })

results.sort(
    key=lambda item: item.get("size_bytes", 0),
    reverse=True
)

report = {
    "checked_at": datetime.now().isoformat(),
    "files_checked": len(results),
    "large_file_limit_mb": MAX_FILE_SIZE_MB,
    "files": results
}

output_file = REPORT_DIR / "json_file_size_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("JSON FILE SIZE MONITOR")
print("----------------------")
print(f"Files checked: {len(results)}")

for item in results:
    print(
        f"{item['file']} | "
        f"{item.get('size_mb', 'N/A')} MB | "
        f"{item['status']}"
    )

print("----------------------")
print(f"Report saved: {output_file}")