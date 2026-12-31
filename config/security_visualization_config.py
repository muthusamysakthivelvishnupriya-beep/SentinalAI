
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SECURITY_VISUALIZATION_SETTINGS = {
    "event_log_file": PROJECT_ROOT / "logs" / "security_incidents.json",
    "threat_score_file": PROJECT_ROOT / "logs" / "final_ai_threat_scores.json",
    "output_directory": PROJECT_ROOT / "reports",
    "chart_style": "dark_background",
    "figure_size": (12, 6),
    "dpi": 120
}

if __name__ == "__main__":
    print("SentinelAI Security Visualization Configuration")
    print("Event Log:", SECURITY_VISUALIZATION_SETTINGS["event_log_file"])
    print("Threat Scores:", SECURITY_VISUALIZATION_SETTINGS["threat_score_file"])
    print("Output Directory:", SECURITY_VISUALIZATION_SETTINGS["output_directory"])
    print("Configuration loaded successfully.")
