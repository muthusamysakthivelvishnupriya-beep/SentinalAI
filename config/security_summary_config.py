
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SECURITY_SUMMARY_SETTINGS = {
    "incident_file": PROJECT_ROOT / "logs" / "security_incidents.json",
    "threat_score_file": PROJECT_ROOT / "logs" / "final_ai_threat_scores.json",
    "report_directory": PROJECT_ROOT / "reports",
    "summary_filename": "sentinelai_final_security_summary.json",
    "include_risk_distribution": True,
    "include_event_statistics": True,
    "include_timestamp": True
}

if __name__ == "__main__":
    SECURITY_SUMMARY_SETTINGS["report_directory"].mkdir(
        parents=True, exist_ok=True
    )

    print("SentinelAI Security Summary Configuration")
    print("Incident File:", SECURITY_SUMMARY_SETTINGS["incident_file"])
    print("Report Directory:", SECURITY_SUMMARY_SETTINGS["report_directory"])
    print("Configuration loaded successfully.")
