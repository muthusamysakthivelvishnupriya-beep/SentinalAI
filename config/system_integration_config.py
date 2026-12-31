from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INTEGRATION_SETTINGS = {
    "project_name": "SentinelAI",
    "version": "1.0",
    "log_directory": PROJECT_ROOT / "logs",
    "report_directory": PROJECT_ROOT / "reports",
    "config_directory": PROJECT_ROOT / "config",
    "source_directory": PROJECT_ROOT / "src",
    "dashboard_directory": PROJECT_ROOT / "dashboard",
    "required_directories": [
        "logs",
        "reports",
        "config",
        "src",
        "dashboard",
        "data"
    ]
}

print("SentinelAI System Integration Configuration Loaded")