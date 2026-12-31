
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "sample_logs.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "security_log_integration_test.json"


def run_security_log_test():

    print("\n======================================")
    print(" SENTINELAI - SECURITY LOG INTEGRATION")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Sample security log file not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read security logs:", error)
        return

    if not isinstance(records, list):
        print("Invalid security log format. Expected a JSON list.")
        return

    valid_records = [
        item for item in records
        if isinstance(item, dict)
    ]

    invalid_records = len(records) - len(valid_records)

    ip_counts = Counter(
        item.get("ip_address", "Unknown")
        for item in valid_records
    )

    failed_count = 0
    successful_count = 0

    for item in valid_records:

        status = str(item.get("status", "")).lower()

        if status in ["failed", "failure"]:
            failed_count += 1

        elif status in ["success", "successful"]:
            successful_count += 1

    results = {
        "test_name": "Security Log Integration Test",
        "total_records": len(records),
        "valid_records": len(valid_records),
        "invalid_records": invalid_records,
        "unique_ip_addresses": len(ip_counts),
        "failed_logins": failed_count,
        "successful_logins": successful_count,
        "status": "PASSED" if valid_records else "NO VALID RECORDS"
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nSECURITY LOG TEST RESULTS")
    print("-" * 40)

    for key, value in results.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("\nIP ACTIVITY")
    for ip, count in ip_counts.items():
        print(ip, ":", count, "events")

    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    run_security_log_test()
