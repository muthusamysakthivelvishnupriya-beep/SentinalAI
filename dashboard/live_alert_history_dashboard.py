import json
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ALERT_FILE = PROJECT_ROOT / "logs" / "live_alert_history.json"

st.set_page_config(
    page_title="SentinelAI Alert History",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 SentinelAI Live Alert History")
st.caption("Historical High and Critical Security Alerts")


def load_alerts():
    if not ALERT_FILE.exists():
        return []

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, OSError) as error:
        st.error(f"Unable to load alerts: {error}")
        return []


alerts = [
    alert for alert in load_alerts()
    if isinstance(alert, dict)
]

high = sum(
    alert.get("severity") == "HIGH"
    for alert in alerts
)

critical = sum(
    alert.get("severity") == "CRITICAL"
    for alert in alerts
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Alerts", len(alerts))
col2.metric("High Alerts", high)
col3.metric("Critical Alerts", critical)

st.divider()

st.subheader("Alert History")

if alerts:
    for alert in reversed(alerts):
        severity = str(
            alert.get("severity", "UNKNOWN")
        ).upper()

        with st.expander(
            f"{severity} | {alert.get('ip_address', 'Unknown')}"
        ):
            st.write(
                "Event Time:",
                alert.get("event_timestamp", "Unknown")
            )
            st.write(
                "Recorded Time:",
                alert.get("recorded_at", "Unknown")
            )
            st.write(
                "Message:",
                alert.get("message", "No message")
            )
            st.write(
                "Alert ID:",
                alert.get("alert_id", "Unknown")
            )
else:
    st.info("No saved security alerts available.")

st.caption("Alert history is stored locally in JSON format.")