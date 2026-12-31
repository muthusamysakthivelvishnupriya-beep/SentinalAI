
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILES_TO_VALIDATE = [
    "logs/advanced_ai_analysis.json",
    "logs/recognized_threat_patterns.json",
    "logs/behavioral_anomalies.json",
    "logs/ai_risk_predictions.json",
    "logs/ai_threat_intelligence_enriched.json",
    "logs/final_ai_threat_scores.json",
    "logs/ai_analysis_history.json",
    "logs/notification_history.json",
    "logs/managed_security_events.json",
    "logs/security_incidents.json"
]

OUTPUT_FILE = (
    PROJECT_ROOT / "logs" /
    "data_consistency_results.json"
)


def validate_file(relative_path):

    path = PROJECT_ROOT / relative_path

    if not path.exists():
        return {
            "file": relative_path,
            "status": "MISSING",
            "record_count": 0
        }

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, (list, dict)):
            status = "INVALID STRUCTURE"
            count = 0

        else:
            status = "VALID JSON"
            count = len(data)

        return {
            "file": relative_path,
            "status": status,
            "record_count": count
        }

    except json.JSONDecodeError:
        return {
            "file": relative_path,
            "status": "INVALID JSON",
            "record_count": 0
        }

    except OSError as error:
        return {
            "file": relative_path,
            "status": "READ ERROR: " + str(error),
            "record_count": 0
        }


def run_consistency_validation():

    print("\n======================================")
    print(" SENTINELAI - DATA CONSISTENCY VALIDATOR")
    print("======================================")

    results = [
        validate_file(path)
        for path in FILES_TO_VALIDATE
    ]

    valid = sum(
        item["status"] == "VALID JSON"
        for item in results
    )

    invalid = len(results) - valid

    summary = {
        "test_name": "Data Consistency Validation",
        "total_files": len(results),
        "valid_files": valid,
        "invalid_or_missing_files": invalid,
        "results": results
    }

    summary["overall_status"] = (
        "PASSED" if invalid == 0 else "NEEDS REVIEW"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    for item in results:
        print(
            f"[{item['status']}] {item['file']} "
            f"({item['record_count']} records)"
        )

    print("\nCONSISTENCY SUMMARY")
    print("-" * 40)
    print("Total files:", len(results))
    print("Valid files:", valid)
    print("Invalid or missing:", invalid)
    print("Overall status:", summary["overall_status"])
    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    run_consistency_validation()
