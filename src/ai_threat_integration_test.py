
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_ANALYSIS_FILE = PROJECT_ROOT / "logs" / "advanced_ai_analysis.json"
PATTERN_FILE = PROJECT_ROOT / "logs" / "recognized_threat_patterns.json"
BEHAVIOR_FILE = PROJECT_ROOT / "logs" / "behavioral_anomalies.json"
PREDICTION_FILE = PROJECT_ROOT / "logs" / "ai_risk_predictions.json"

OUTPUT_FILE = PROJECT_ROOT / "logs" / "ai_threat_integration_test.json"


def load_json(path):

    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


def run_ai_integration_test():

    print("\n======================================")
    print(" SENTINELAI - AI THREAT INTEGRATION TEST")
    print("======================================")

    files = {
        "AI Analysis": AI_ANALYSIS_FILE,
        "Threat Patterns": PATTERN_FILE,
        "Behavioral Anomalies": BEHAVIOR_FILE,
        "Risk Predictions": PREDICTION_FILE
    }

    results = []
    loaded_data = {}

    for name, path in files.items():

        data = load_json(path)

        valid = isinstance(data, list)

        results.append({
            "module": name,
            "file_exists": path.exists(),
            "valid_json_list": valid,
            "status": "PASSED" if valid else "FAILED"
        })

        if valid:
            loaded_data[name] = data

        print(
            f"[{'PASSED' if valid else 'FAILED'}] {name}"
        )

    prediction_records = loaded_data.get("Risk Predictions", [])

    valid_scores = 0

    for record in prediction_records:

        if not isinstance(record, dict):
            continue

        try:
            score = float(record.get("overall_risk_score"))
            if 0 <= score <= 100:
                valid_scores += 1
        except (ValueError, TypeError):
            pass

    summary = {
        "test_name": "AI Threat Integration Test",
        "modules_tested": len(files),
        "modules_passed": sum(
            item["status"] == "PASSED" for item in results
        ),
        "modules_failed": sum(
            item["status"] == "FAILED" for item in results
        ),
        "prediction_records": len(prediction_records),
        "valid_risk_scores": valid_scores,
        "module_results": results
    }

    summary["overall_status"] = (
        "PASSED"
        if summary["modules_failed"] == 0
        and valid_scores == len(prediction_records)
        else "NEEDS REVIEW"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nAI INTEGRATION SUMMARY")
    print("-" * 40)
    print("Modules passed:", summary["modules_passed"])
    print("Modules failed:", summary["modules_failed"])
    print("Prediction records:", summary["prediction_records"])
    print("Valid risk scores:", summary["valid_risk_scores"])
    print("Overall status:", summary["overall_status"])
    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    run_ai_integration_test()
