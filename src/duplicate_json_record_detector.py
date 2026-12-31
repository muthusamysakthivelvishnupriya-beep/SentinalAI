import json
from pathlib import Path
from datetime import datetime
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

SEARCH_DIRS = [
    PROJECT_ROOT / "logs",
    PROJECT_ROOT / "data",
]

results = []
total_records = 0
total_duplicates = 0


def extract_records(data):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ("records", "events", "alerts", "incidents"):
            value = data.get(key)
            if isinstance(value, list):
                return value

    return []


for directory in SEARCH_DIRS:
    if not directory.exists():
        continue

    for file_path in directory.rglob("*.json"):
        try:
            with file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            records = extract_records(data)
            total_records += len(records)

            serialized = [
                json.dumps(record, sort_keys=True, default=str)
                for record in records
            ]

            counts = Counter(serialized)
            duplicate_count = sum(
                count - 1 for count in counts.values() if count > 1
            )

            total_duplicates += duplicate_count

            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "records_checked": len(records),
                "duplicate_records": duplicate_count,
                "status": "DUPLICATES_FOUND"
                if duplicate_count else "NO_DUPLICATES"
            })

        except Exception as error:
            results.append({
                "file": str(file_path.relative_to(PROJECT_ROOT)),
                "status": "ERROR",
                "error": str(error)
            })


report = {
    "checked_at": datetime.now().isoformat(),
    "total_records": total_records,
    "total_duplicate_records": total_duplicates,
    "files": results
}

output_file = REPORT_DIR / "duplicate_json_record_report.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("DUPLICATE JSON RECORD CHECK")
print("---------------------------")
print(f"Records checked: {total_records}")
print(f"Duplicate records: {total_duplicates}")

for item in results:
    print(f"{item['file']} : {item['status']}")

print("---------------------------")
print(f"Report saved: {output_file}")