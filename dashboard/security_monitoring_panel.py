
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EVENT_FILE = PROJECT_ROOT / "logs" / "security_event_history.json"

st.set_page_config(
    page_title="SentinelAI | Security Monitoring",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #07111f, #101d35);
}
h1, h2, h3 {
    color: #00e5ff !important;
}
div[data-testid="stMetric"] {
    background: #14243a;
    border: 1px solid #164e63;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


def load_security_events():

    if not EVENT_FILE.exists():
        return []

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

        return records if isinstance(records, list) else []

    except (json.JSONDecodeError, OSError):
        return []


st.title("🛡️ SentinelAI Security Monitoring")
st.caption("Security Event Analysis and Threat Investigation")

records = load_security_events()

if not records:
    st.warning("No security events available.")
    st.stop()

dataframe = pd.DataFrame(records)

# Summary metrics
total_events = len(dataframe)

unique_ips = (
    dataframe["ip_address"].nunique()
    if "ip_address" in dataframe.columns else 0
)

high_risk = (
    dataframe["risk_level"].isin(["HIGH", "CRITICAL"]).sum()
    if "risk_level" in dataframe.columns else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Security Events", total_events)
col2.metric("Unique IP Addresses", unique_ips)
col3.metric("High/Critical Events", high_risk)

st.divider()

# Risk distribution
st.subheader("📊 Security Risk Distribution")

if "risk_level" in dataframe.columns:

    severity_counts = (
        dataframe["risk_level"]
        .fillna("UNKNOWN")
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = ["Risk Level", "Count"]

    figure = px.bar(
        severity_counts,
        x="Risk Level",
        y="Count",
        color="Risk Level",
        title="Security Event Risk Analysis",
        color_discrete_map={
            "HIGH": "#ff1744",
            "MEDIUM": "#ff9100",
            "LOW": "#00e676",
            "UNKNOWN": "#90a4ae"
        }
    )

    figure.update_layout(template="plotly_dark")

    st.plotly_chart(figure, use_container_width=True)

st.divider()

# Event table
st.subheader("📋 Security Event Records")

st.dataframe(
    dataframe,
    use_container_width=True,
    hide_index=True
)

st.success("Security monitoring panel loaded successfully.")

st.caption(
    "SentinelAI | Security Monitoring Development Build"
)
