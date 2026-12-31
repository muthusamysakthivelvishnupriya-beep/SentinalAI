
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ADVANCED_NOTIFICATION_CONFIG = {
    "enabled": True,

    "alert_file": PROJECT_ROOT / "logs" / "automated_threat_alerts.json",

    "notification_history_file": (
        PROJECT_ROOT / "logs" / "advanced_notification_history.json"
    ),

    "notification_report_file": (
        PROJECT_ROOT / "reports" / "advanced_notification_report.txt"
    ),

    "high_risk_threshold": 70,
    "critical_risk_threshold": 90,

    "notify_high_risk": True,
    "notify_critical_risk": True,

    "email_notifications_enabled": False,
    "desktop_notifications_enabled": False,

    "maximum_notifications_per_run": 100
}

print("SentinelAI advanced notification configuration loaded.")
