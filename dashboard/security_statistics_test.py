import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
REPORT_FILE = PROJECT_ROOT / "reports" / "sentinelai_final_security_summary.json"


def run_test():
    print("\n===== SECURITY STATISTICS TEST =====")

    if not INCIDENT_FILE.exists() or not REPORT_FILE.exists():
        print("FAILED: Required JSON file is missing.")
        return

    try:
        with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
            incidents_data = json.load(file)

        with open(REPORT_FILE, "r", encoding="utf-8") as file:
            report = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print(f"FAILED: {error}")
        return

    if isinstance(incidents_data, list):
        incidents = incidents_data
    elif isinstance(incidents_data, dict):
        incidents = incidents_data.get("incidents", [])
    else:
        incidents = []

    valid_incidents = [
        item for item in incidents if isinstance(item, dict)
    ]

    expected_total = len(valid_incidents)
    actual_total = report.get("total_security_events")

    if expected_total != actual_total:
        print("FAILED: Total event count mismatch.")
        print(f"Expected: {expected_total}")
        print(f"Actual: {actual_total}")
        return

    expected_ips = {}

    for incident in valid_incidents:
        ip = str(incident.get("ip_address", incident.get("ip", "Unknown")))
        expected_ips[ip] = expected_ips.get(ip, 0) + 1

    if expected_ips != report.get("ip_event_statistics", {}):
        print("FAILED: IP statistics mismatch.")
        return

    risk_percentages = report.get("risk_percentages", {})

    if expected_total > 0:
        percentage_total = sum(risk_percentages.values())

        if abs(percentage_total - 100) > 0.1:
            print("FAILED: Risk percentages do not total approximately 100%.")
            return
    elif risk_percentages:
        print("FAILED: Percentages should be empty when there are no events.")
        return

    print("PASS: Total event count matches incident data.")
    print("PASS: IP statistics match incident data.")
    print("PASS: Risk percentages are consistent.")
    print("\nSecurity statistics test completed successfully.")


if __name__ == "__main__":
    run_test()