
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DASHBOARD_SETTINGS = {
    "project_name": "SentinelAI",
    "dashboard_title": "SentinelAI Security Operations Center",
    "dashboard_mode": "Advanced",
    "dark_theme": True,
    "show_ai_analysis": True,
    "show_threat_intelligence": True,
    "show_security_incidents": True,
    "show_notifications": True,
    "show_analytics": True,
    "enable_data_refresh": True
}

DASHBOARD_DATA_FILES = {
    "ai_predictions": (
        PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
    ),
    "threat_intelligence": (
        PROJECT_ROOT / "logs" / "ai_threat_intelligence_enriched.json"
    ),
    "security_incidents": (
        PROJECT_ROOT / "logs" / "security_incidents.json"
    ),
    "notifications": (
        PROJECT_ROOT / "logs" / "notification_history.json"
    ),
    "security_events": (
        PROJECT_ROOT / "logs" / "managed_security_events.json"
    )
}

DASHBOARD_LOG_DIRECTORY = PROJECT_ROOT / "logs"


def display_dashboard_config():

    print("\n==========================================")
    print(" SENTINELAI - DASHBOARD INTEGRATION CONFIG")
    print("==========================================")

    print("Project:", DASHBOARD_SETTINGS["project_name"])
    print("Dashboard:", DASHBOARD_SETTINGS["dashboard_title"])
    print("Mode:", DASHBOARD_SETTINGS["dashboard_mode"])

    print("\nDashboard Modules:")

    for key, value in DASHBOARD_SETTINGS.items():
        if key.startswith("show_"):
            print(key.replace("show_", "").title(), ":", value)

    DASHBOARD_LOG_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\nConfigured data sources:")

    for name, path in DASHBOARD_DATA_FILES.items():
        print(name, ":", path)

    print("\nDashboard configuration initialized successfully!")


if __name__ == "__main__":
    display_dashboard_config()
