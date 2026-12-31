from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

THREAT_DETECTION_CONFIG = {
    "enabled": True,
    "incident_file": PROJECT_ROOT / "logs" / "security_incidents.json",
    "alert_file": PROJECT_ROOT / "logs" / "automated_threat_alerts.json",
    "high_risk_threshold": 70,
    "critical_risk_threshold": 90,
    "failed_login_threshold": 5,
    "monitor_suspicious_ips": True,
    "monitor_repeated_failures": True,
    "monitor_high_risk_events": True
}

print("SentinelAI automated threat configuration loaded.")