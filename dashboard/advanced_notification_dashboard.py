import json
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HISTORY_FILE = PROJECT_ROOT / "logs" / "advanced_notification_history.json"
PRIORITY_FILE = PROJECT_ROOT / "logs" / "prioritized_security_alerts.json"

st.set_page_config(
    page_title="SentinelAI Notifications",
    page_icon="🔔",
    layout="wide"
)

st.title("🔔 SentinelAI - Advanced Notification Dashboard")
st.caption("Security alert monitoring and notification history")

def load_json(path):
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            for key in ["alerts", "records", "notifications", "history"]:
                if isinstance(data.get(key), list):
                    return data[key]

        return []

    except (json.JSONDecodeError, OSError):
        return []

history = load_json(HISTORY_FILE)
prioritized = load_json(PRIORITY_FILE)

alerts = prioritized if prioritized else history

critical = [
    alert for alert in alerts
    if str(alert.get("severity", "")).upper() == "CRITICAL"
]

high = [
    alert for alert in alerts
    if str(alert.get("severity", "")).upper() == "HIGH"
]

col1, col2, col3 = st.columns(3)

col1.metric("Total Notifications", len(alerts))
col2.metric("Critical Alerts", len(critical))
col3.metric("High Risk Alerts", len(high))

st.divider()

st.subheader("Notification Records")

if alerts:
    st.dataframe(alerts, use_container_width=True)

    st.subheader("Alert Details")

    for index, alert in enumerate(alerts, start=1):
        severity = str(alert.get("severity", "UNKNOWN")).upper()

        with st.expander(
            f"Alert {index} - {severity}"
        ):
            st.json(alert)

else:
    st.warning(
        "No notification records found. "
        "Run the notification history manager first."
    )

st.divider()

st.subheader("Data Sources")
st.write(f"History file: `{HISTORY_FILE}`")
st.write(f"Priority file: `{PRIORITY_FILE}`")