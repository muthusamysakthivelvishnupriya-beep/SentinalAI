from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

THREAT_ANALYTICS_SETTINGS = {
    "project_name": "SentinelAI",
    "analytics_title": "Interactive Threat Analytics",
    "enable_ip_analysis": True,
    "enable_risk_distribution": True,
    "enable_threat_trends": True,
    "enable_risk_comparison": True,
    "enable_visualization": True,
    "enable_export": True
}

ANALYTICS_DATA_FILES = {
    "ai_threat_scores": (
        PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
    ),
    "ip_threat_database": (
        PROJECT_ROOT / "data" / "ip_threat_database.json"
    ),
    "threat_score_history": (
        PROJECT_ROOT / "data" / "threat_score_history.json"
    ),
    "ai_analysis_history": (
        PROJECT_ROOT / "logs" / "ai_analysis_history.json"
    )
}

ANALYTICS_REPORT_DIRECTORY = PROJECT_ROOT / "reports"


def display_analytics_config():

    print("\n==========================================")
    print(" SENTINELAI - THREAT ANALYTICS CONFIG")
    print("==========================================")

    print("Project:", THREAT_ANALYTICS_SETTINGS["project_name"])
    print("Analytics:", THREAT_ANALYTICS_SETTINGS["analytics_title"])

    print("\nEnabled Features:")

    for feature, enabled in THREAT_ANALYTICS_SETTINGS.items():

        if feature.startswith("enable_"):
            print(feature.replace("enable_", "").title(), ":", enabled)

    print("\nConfigured Data Sources:")

    for name, path in ANALYTICS_DATA_FILES.items():
        print(name, ":", path)

    ANALYTICS_REPORT_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\nThreat analytics configuration initialized successfully!")


if __name__ == "__main__":
    display_analytics_config()