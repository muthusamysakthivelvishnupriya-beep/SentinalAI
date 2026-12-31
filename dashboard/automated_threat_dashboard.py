
import json
from pathlib import Path

import streamlit as st
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ALERT_FILE = PROJECT_ROOT / "logs" / "automated_threat_alerts.json"
SCORE_FILE = PROJECT_ROOT / "logs" / "automated_threat_scores.json"

st.set_page_config(
    page_title="SentinelAI - Automated Threat Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI")
st.subheader("Automated Threat Detection Dashboard")


def load_json(path):
    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return None


alerts = load_json(ALERT_FILE)
scores = load_json(SCORE_FILE)

if isinstance(alerts, dict):
    alerts = alerts.get("alerts", [])

if isinstance(scores, dict):
    scores = scores.get("scores", scores.get("results", []))

if not isinstance(alerts, list):
    alerts = []

if not isinstance(scores, list):
    scores = []

st.markdown("---")

col1, col2, col3 = st.columns(3)

col1.metric("Total Threat Alerts", len(alerts))

high_count = sum(
    1 for alert in alerts
    if isinstance(alert, dict)
    and alert.get("severity") == "HIGH"
)

critical_count = sum(
    1 for alert in alerts
    if isinstance(alert, dict)
    and alert.get("severity") == "CRITICAL"
)

col2.metric("High Threats", high_count)
col3.metric("Critical Threats", critical_count)

st.markdown("---")

st.subheader("🚨 Automated Threat Alerts")

if alerts:
    alert_df = pd.DataFrame(alerts)
    st.dataframe(alert_df, use_container_width=True)
else:
    st.info("No automated threat alerts available yet.")

st.subheader("📊 Threat Score Records")

if scores:
    score_df = pd.DataFrame(scores)
    st.dataframe(score_df, use_container_width=True)
else:
    st.warning("No threat score records available.")

st.caption("SentinelAI | Rule-based automated threat monitoring")
