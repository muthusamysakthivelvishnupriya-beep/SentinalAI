import json
from pathlib import Path
from datetime import datetime
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "logs" / "integrated_security_data.json"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "unified_security_summary.json"

def main():
    print("=" * 55)
    print("SENTINELAI UNIFIED SECURITY SUMMARY")
    print("=" * 55)

    if not INPUT_FILE.exists():
        print("ERROR: Integrated security data file not found.")
        print("Run integrated_security_data_collector.py first.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    records = data.get("records", [])

    severity_counts = Counter()
    source_counts = Counter()

    for item in records:
        record = item.get("record", {})

        severity = str(
            record.get("severity", "UNKNOWN")
        ).upper()

        source = item.get("source_file", "UNKNOWN")

        severity_counts[severity] += 1
        source_counts[source] += 1

    summary = {
        "generated_at": datetime.now().isoformat(),
        "total_records": len(records),
        "severity_counts": dict(severity_counts),
        "source_file_counts": dict(source_counts)
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("Total records:", len(records))
    print("\nSeverity summary:")

    for severity, count in severity_counts.items():
        print(f"{severity}: {count}")

    print("\nSummary saved:", OUTPUT_FILE)
    print("=" * 55)

if __name__ == "__main__":
    main()