import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

SEARCH_DIRS = [
    PROJECT_ROOT / "src",
    PROJECT_ROOT / "dashboard",
    PROJECT_ROOT / "config",
    PROJECT_ROOT / "reports",
]

MAX_SIZE_KB = 100
results = []

for directory in SEARCH_DIRS:
    if not directory.exists():
        continue

    for file_path in directory.rglob("*.py"):
        try:
            size_bytes = file_path.stat().st_size
            size_kb = round(size_bytes / 1024, 2)

            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "size_bytes": size_bytes,
                "size_kb": size_kb,
                "status": (
                    "LARGE_FILE"
                    if size_kb > MAX_SIZE_KB
                    else "NORMAL"
                )
            })

        except OSError as error:
            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "status": "READ_ERROR",
                "error": str(error)
            })

results.sort(
    key=lambda item: item.get("size_bytes", 0),
    reverse=True
)

report = {
    "checked_at": datetime.now().isoformat(),
    "python_files_checked": len(results),
    "large_file_limit_kb": MAX_SIZE_KB,
    "results": results
}

output_file = REPORT_DIR / "python_file_size_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("PYTHON FILE SIZE ANALYSIS")
print("-------------------------")
print(f"Files checked: {len(results)}")

for item in results:
    print(
        f"{item['file']} | "
        f"{item.get('size_kb', 'N/A')} KB | "
        f"{item['status']}"
    )

print("-------------------------")
print(f"Report saved: {output_file}")