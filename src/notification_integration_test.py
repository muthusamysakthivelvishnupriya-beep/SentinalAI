
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ALERT_FILE = PROJECT_ROOT / "logs" / "advanced_login_alerts.json"
NOTIFICATION_FILE = PROJECT_ROOT / "logs" / "notification_history.json"
PRIORITY_FILE = PROJECT_ROOT / "logs" / "prioritized_notifications.json"
STATUS_FILE = PROJECT_ROOT / "logs" / "notification_status.json"

OUTPUT_FILE = PROJECT_ROOT / "logs" / "notification_integration_test.json"


def load_json(path):

    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


def run_notification_test():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION INTEGRATION")
    print("======================================")

    sources = {
        "Security Alerts": ALERT_FILE,
        "Notification History": NOTIFICATION_FILE,
        "Prioritized Notifications": PRIORITY_FILE,
        "Notification Status": STATUS_FILE
    }

    results = []
    loaded = {}

    for name, path in sources.items():

        data = load_json(path)
        valid = isinstance(data, (list, dict))

        results.append({
            "module": name,
            "status": "PASSED" if valid else "FAILED"
        })

        if valid:
            loaded[name] = data

        print(f"[{'PASSED' if valid else 'FAILED'}] {name}")

    history = loaded.get("Notification History", [])

    if isinstance(history, list):
        history_count = len(history)
    elif isinstance(history, dict):
        history_count = 1
    else:
        history_count = 0

    summary = {
        "test_name": "Notification Integration Test",
        "modules_passed": sum(
            item["status"] == "PASSED" for item in results
        ),
        "modules_failed": sum(
            item["status"] == "FAILED" for item in results
        ),
        "notification_history_entries": history_count,
        "module_results": results
    }

    summary["overall_status"] = (
        "PASSED"
        if summary["modules_failed"] == 0
        else "NEEDS REVIEW"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nNOTIFICATION TEST SUMMARY")
    print("-" * 40)
    print("Modules passed:", summary["modules_passed"])
    print("Modules failed:", summary["modules_failed"])
    print("History entries:", history_count)
    print("Overall status:", summary["overall_status"])
    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    run_notification_test()
