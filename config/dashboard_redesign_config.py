from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DASHBOARD_SETTINGS = {
    "title": "SentinelAI | Advanced Security Center",
    "page_icon": "🛡️",
    "layout": "wide",
    "theme": "dark",
    "refresh_interval": 30,
    "show_sidebar": True,
    "show_security_metrics": True,
    "show_threat_analytics": True,
    "show_ip_statistics": True,
    "show_security_reports": True
}

DASHBOARD_PATHS = {
    "logs": PROJECT_ROOT / "logs",
    "reports": PROJECT_ROOT / "reports",
    "data": PROJECT_ROOT / "data"
}

print("SentinelAI dashboard configuration loaded.")