import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOGS_DIR = PROJECT_ROOT / "logs"

INPUT_FILES = [
    "security_incidents.json",
    "automated_threat_alerts.json",
    "advanced_notification_history.json",
    "prioritized_security_alerts.json"
]

def load_records(filename):
    path = LOGS_DIR / filename

    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            for key in ["alerts", "records", "incidents", "history"]:
                if isinstance(data.get(key), list):
                    return data[key]

        return []

    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not read {filename}: {error}")
        return []

def main():
    print("=" * 55)
    print("SENTINELAI INTEGRATED SECURITY DATA COLLECTOR")
    print("=" * 55)

    collected = []

    for filename in INPUT_FILES:
        records = load_records(filename)
        print(f"{filename}: {len(records)} records")

        for record in records:
            if isinstance(record, dict):
                collected.append({
                    "source_file": filename,
                    "record": record
                })

    output = {
        "generated_at": datetime.now().isoformat(),
        "total_records": len(collected),
        "records": collected
    }

    output_file = LOGS_DIR / "integrated_security_data.json"

    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("-" * 55)
    print("Total collected records:", len(collected))
    print("Output saved:", output_file)
    print("=" * 55)

if __name__ == "__main__":
    main()