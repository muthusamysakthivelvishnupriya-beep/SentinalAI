
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INTEGRATION_SETTINGS = {
    "project_name": "SentinelAI",
    "testing_enabled": True,
    "validate_files": True,
    "validate_json": True,
    "test_security_modules": True,
    "test_ai_modules": True,
    "test_ip_modules": True,
    "test_notification_modules": True,
    "test_incident_modules": True,
    "save_test_results": True
}

LOG_DIRECTORY = PROJECT_ROOT / "logs"
DATA_DIRECTORY = PROJECT_ROOT / "data"
REPORT_DIRECTORY = PROJECT_ROOT / "reports"

TEST_RESULT_FILE = (
    LOG_DIRECTORY / "integration_test_results.json"
)

TEST_REPORT_FILE = (
    REPORT_DIRECTORY / "integration_test_report.txt"
)


def display_integration_config():

    print("\n======================================")
    print(" SENTINELAI - INTEGRATION TEST CONFIG")
    print("======================================")

    print("Project:", INTEGRATION_SETTINGS["project_name"])
    print("Testing Enabled:", INTEGRATION_SETTINGS["testing_enabled"])
    print("File Validation:", INTEGRATION_SETTINGS["validate_files"])
    print("JSON Validation:", INTEGRATION_SETTINGS["validate_json"])

    print("\nTesting Modules:")
    for key, value in INTEGRATION_SETTINGS.items():
        if key.startswith("test_"):
            print(key.replace("test_", "").title(), ":", value)

    LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)
    DATA_DIRECTORY.mkdir(parents=True, exist_ok=True)
    REPORT_DIRECTORY.mkdir(parents=True, exist_ok=True)

    print("\nConfiguration initialized successfully!")
    print("Project directory:", PROJECT_ROOT)


if __name__ == "__main__":
    display_integration_config()
