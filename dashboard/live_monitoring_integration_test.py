import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "config/live_monitoring_config.py",
    "dashboard/live_security_log_reader.py",
    "dashboard/live_log_change_detector.py",
    "dashboard/live_security_event_counter.py",
    "dashboard/live_threat_alert_detector.py",
    "dashboard/live_monitoring_dashboard.py",
    "dashboard/live_alert_history.py",
    "dashboard/live_alert_history_dashboard.py"
]

LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def run_test():
    print("\n===== LIVE MONITORING INTEGRATION TEST =====")

    passed = 0
    failed = 0

    for relative_path in REQUIRED_FILES:
        if (PROJECT_ROOT / relative_path).exists():
            print(f"PASS: {relative_path}")
            passed += 1
        else:
            print(f"FAIL: {relative_path}")
            failed += 1

    print("\n===== SECURITY LOG VALIDATION =====")

    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            if isinstance(data, list):
                print(f"PASS: Valid JSON log ({len(data)} records)")
            elif isinstance(data, dict):
                incidents = data.get("incidents", [])
                if isinstance(incidents, list):
                    print(f"PASS: Valid JSON log ({len(incidents)} records)")
                else:
                    print("FAIL: 'incidents' must be a list")
                    failed += 1
            else:
                print("FAIL: Unexpected JSON structure")
                failed += 1

        except (json.JSONDecodeError, OSError) as error:
            print(f"FAIL: Cannot read security log: {error}")
            failed += 1
    else:
        print("FAIL: Security incident file not found")
        failed += 1

    print("\n===== TEST SUMMARY =====")
    print(f"Passed checks: {passed}")
    print(f"Failed checks: {failed}")

    if failed == 0:
        print("Live monitoring integration test completed.")
    else:
        print("Some integration checks failed.")


if __name__ == "__main__":
    run_test()