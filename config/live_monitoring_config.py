from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

LIVE_MONITORING_CONFIG = {
    "enabled": True,
    "refresh_interval": 5,
    "max_display_events": 100,
    "monitor_file": PROJECT_ROOT / "logs" / "security_incidents.json",
    "supported_formats": ["json"],
    "show_timestamp": True,
    "show_severity": True,
    "show_ip_address": True
}

print("SentinelAI live monitoring configuration loaded.")