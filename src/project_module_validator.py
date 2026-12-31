
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "config/settings.py",
    "config/ai_analysis_config.py",
    "config/integration_test_config.py",
    "data/sample_logs.json",
    "data/ai_training_data.csv",
    "data/ip_threat_database.json",
    "src/log_analyzer.py",
    "src/threat_detector.py",
    "src/ai_threat_detector.py",
    "src/advanced_ai_threat_analyzer.py",
    "src/threat_pattern_recognition.py",
    "src/behavioral_anomaly_analyzer.py",
    "src/ai_risk_prediction_engine.py",
    "src/ai_threat_intelligence_integration.py",
    "src/ai_threat_scoring_engine.py",
    "src/ai_analysis_history_logger.py",
    "src/ai_threat_analysis_report.py",
    "src/threat_notification_engine.py",
    "src/security_event_collector.py",
    "src/security_incident_tracker.py",
    "dashboard/app.py"
]

OUTPUT_FILE = (
    PROJECT_ROOT / "logs" /
    "project_module_validation.json"
)


def validate_project_modules():

    print("\n======================================")
    print(" SENTINELAI - PROJECT MODULE VALIDATOR")
    print("======================================")

    results = []

    for relative_path in REQUIRED_FILES:

        full_path = PROJECT_ROOT / relative_path
        exists = full_path.is_file()

        results.append({
            "file": relative_path,
            "status": "AVAILABLE" if exists else "MISSING"
        })

        symbol = "OK" if exists else "MISSING"
        print(f"[{symbol}] {relative_path}")

    available = sum(
        item["status"] == "AVAILABLE" for item in results
    )

    missing = len(results) - available

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nVALIDATION SUMMARY")
    print("-" * 40)
    print("Total files checked:", len(results))
    print("Available:", available)
    print("Missing:", missing)
    print("Saved at:", OUTPUT_FILE)

    if missing == 0:
        print("\nAll required project files are available!")
    else:
        print("\nSome project files are missing. Review the list above.")


if __name__ == "__main__":
    validate_project_modules()
