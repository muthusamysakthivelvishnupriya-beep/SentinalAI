
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

IP_INTELLIGENCE_CONFIG = {
    "enabled": True,
    "incident_file": PROJECT_ROOT / "logs" / "security_incidents.json",
    "reputation_file": PROJECT_ROOT / "logs" / "ip_reputation_results.json",
    "analysis_file": PROJECT_ROOT / "logs" / "ip_intelligence_results.json",
    "high_risk_threshold": 70,
    "critical_risk_threshold": 90,
    "suspicious_ip_threshold": 5,
    "enable_reputation_analysis": True,
    "enable_ip_pattern_analysis": True,
    "enable_threat_correlation": True
}

print("SentinelAI IP intelligence configuration loaded.")
