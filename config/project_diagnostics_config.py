from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DIAGNOSTICS_CONFIG = {
    "project_name": "SentinelAI",
    "project_root": PROJECT_ROOT,

    "scan_directories": [
        "src",
        "dashboard",
        "reports",
        "config"
    ],

    "ignored_directories": [
        "__pycache__",
        "venv",
        ".git"
    ],

    "performance_settings": {
        "max_python_file_size_kb": 500,
        "max_json_file_size_mb": 10
    },

    "output_report": (
        PROJECT_ROOT / "reports" / "project_diagnostics_report.json"
    )
}


if __name__ == "__main__":
    print("=" * 50)
    print("SENTINELAI PROJECT DIAGNOSTICS")
    print("=" * 50)

    print("Project:", DIAGNOSTICS_CONFIG["project_name"])
    print("Root:", PROJECT_ROOT)
    print("Directories:", len(DIAGNOSTICS_CONFIG["scan_directories"]))
    print("Configuration loaded successfully.")