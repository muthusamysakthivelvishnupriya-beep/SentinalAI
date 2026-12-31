
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

AI_ANALYSIS_SETTINGS = {
    "system_name": "SentinelAI",
    "ai_analysis_enabled": True,
    "behavior_analysis_enabled": True,
    "pattern_recognition_enabled": True,
    "save_analysis_history": True,
    "minimum_risk_score": 35,
    "risk_levels": [
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ]
}

AI_ANALYSIS_DIRECTORY = PROJECT_ROOT / "logs"

AI_ANALYSIS_HISTORY_FILE = (
    AI_ANALYSIS_DIRECTORY / "ai_analysis_history.json"
)

AI_ANALYSIS_RESULT_FILE = (
    AI_ANALYSIS_DIRECTORY / "advanced_ai_analysis.json"
)

AI_ANALYSIS_REPORT_FILE = (
    PROJECT_ROOT / "reports" / "advanced_ai_analysis_report.txt"
)


def display_ai_analysis_config():

    print("\n======================================")
    print(" SENTINELAI - AI ANALYSIS CONFIGURATION")
    print("======================================")

    for key, value in AI_ANALYSIS_SETTINGS.items():
        print(f"{key}: {value}")

    print("\nAI analysis configuration loaded successfully!")


if __name__ == "__main__":
    display_ai_analysis_config()
