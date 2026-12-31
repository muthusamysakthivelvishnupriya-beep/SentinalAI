
import json
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

TEST_FILES = [
    "logs/project_module_validation.json",
    "logs/security_log_integration_test.json",
    "logs/ai_threat_integration_test.json",
    "logs/ip_threat_integration_test.json",
    "logs/notification_integration_test.json",
    "logs/incident_integration_test.json",
    "logs/data_consistency_results.json"
]

REPORT_FILE = (
    PROJECT_ROOT / "reports" /
    "integration_test_report.txt"
)


def load_json(path):

    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


def generate_integration_report():

    print("\n======================================")
    print(" SENTINELAI - INTEGRATION TEST REPORT")
    print("======================================")

    report_lines = [
        "=" * 65,
        "                 SENTINELAI",
        "             INTEGRATION TEST REPORT",
        "=" * 65,
        "",
        "Generated At: " + datetime.now().astimezone().isoformat(),
        "",
        "TEST RESULTS",
        "-" * 65
    ]

    passed = 0
    failed = 0

    for relative_path in TEST_FILES:

        data = load_json(PROJECT_ROOT / relative_path)

        if data is None:
            status = "NOT AVAILABLE"
        elif isinstance(data, list):
            status = "FILE AVAILABLE - REVIEW REQUIRED"
        elif isinstance(data, dict):
            status = data.get("overall_status", "FILE AVAILABLE")

            if status == "PASSED":
                passed += 1
            elif status in ["FAILED", "NEEDS REVIEW"]:
                failed += 1

        report_lines.append(
            relative_path + " : " + str(status)
        )

    report_lines.extend([
        "",
        "SUMMARY",
        "-" * 65,
        "Passed test groups: " + str(passed),
        "Failed or review groups: " + str(failed),
        "",
        "NOTE",
        "-" * 65,
        "This report summarizes available integration test outputs.",
        "Structural checks do not establish real-world detection accuracy.",
        "Project risk scores use heuristic rules and synthetic sample data.",
        "",
        "=" * 65,
        "                 END OF REPORT",
        "=" * 65
    ])

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report_lines))

    print("\nREPORT GENERATED SUCCESSFULLY")
    print("Passed test groups:", passed)
    print("Failed/review groups:", failed)
    print("Report location:", REPORT_FILE)


if __name__ == "__main__":
    generate_integration_report()
