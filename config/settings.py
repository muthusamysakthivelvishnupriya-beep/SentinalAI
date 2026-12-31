
# SentinelAI Configuration Settings

PROJECT_NAME = "SentinelAI"
VERSION = "1.0.0"

# Monitoring Settings
MONITORING_ENABLED = True
MONITORING_INTERVAL = 5

# Security Settings
MAX_FAILED_ATTEMPTS = 3
RISK_LEVELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

# Log Settings
LOG_FILE = "logs/realtime_alerts.json"

# Dashboard Settings
DASHBOARD_TITLE = "SentinelAI Security Dashboard"

print("SentinelAI configuration loaded successfully!")
