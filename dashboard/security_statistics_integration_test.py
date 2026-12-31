import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_FILE = (
    PROJECT_ROOT
    / "reports"
    / "sentinelai_final_security_summary.json"
)


def run_integration_test():
    print("\n===== SECURITY STATISTICS INTEGRATION TEST =====")

    if not REPORT_FILE.exists():
        print("FAILED: Security summary report not found.")
        return

    try:
        with open(REPORT_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"FAILED: Cannot read report: {error}")
        return

    required_fields = [
        "project",
        "generated_at",
        "total_security_events",
        "risk_distribution",
        "ip_event_statistics",
        "risk_percentages"
    ]

    missing = [
        field for field in required_fields
        if field not in data
    ]

    if missing:
        print(f"FAILED: Missing fields: {missing}")
        return

    total = data["total_security_events"]
    risks = data["risk_distribution"]
    percentages = data["risk_percentages"]
    ips = data["ip_event_statistics"]

    if not isinstance(total, int) or total < 0:
        print("FAILED: Invalid total event count.")
        return

    if not all(isinstance(value, int) and value >= 0 for value in risks.values()):
        print("FAILED: Invalid risk counts.")
        return

    if sum(risks.values()) != total:
        print("FAILED: Risk counts do not match total events.")
        return

    if not all(
        isinstance(value, (int, float)) and 0 <= value <= 100
        for value in percentages.values()
    ):
        print("FAILED: Invalid risk percentages.")
        return

    if not all(isinstance(value, int) and value >= 0 for value in ips.values()):
        print("FAILED: Invalid IP event counts.")
        return

    print("PASS: Required report fields exist.")
    print("PASS: Total event count is valid.")
    print("PASS: Risk distribution matches total events.")
    print("PASS: Risk percentages are within valid limits.")
    print("PASS: IP statistics contain valid counts.")
    print("\nSecurity statistics integration test completed.")


if __name__ == "__main__":
    run_integration_test()