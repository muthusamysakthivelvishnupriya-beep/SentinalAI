
import json
import sys
from pathlib import Path

import streamlit as st
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"

st.set_page_config(
    page_title="SentinelAI Security Events",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI - Security Event Dashboard")
st.caption("Security incident monitoring and analysis")

if not EVENT_FILE.exists():
    st.warning("Security incident file not found.")
    st.stop()

with open(EVENT_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

if isinstance(data, dict):
    events = data.get("incidents", [])
elif isinstance(data, list):
    events = data
else:
    events = []

if not isinstance(events, list):
    events = []

records = [event for event in events if isinstance(event, dict)]

if not records:
    st.info("No security incidents available.")
    st.stop()

df = pd.DataFrame(records)

total_events = len(df)
risk_column = "risk_level" if "risk_level" in df.columns else None
status_column = "status" if "status" in df.columns else None

col1, col2, col3 = st.columns(3)

col1.metric("Total Security Events", total_events)

if risk_column:
    col2.metric("Risk Categories", df[risk_column].nunique())
else:
    col2.metric("Risk Categories", "Unavailable")

if status_column:
    col3.metric("Incident Statuses", df[status_column].nunique())
else:
    col3.metric("Incident Statuses", "Unavailable")

st.divider()

if risk_column:
    st.subheader("Risk Distribution")
    risk_counts = df[risk_column].fillna("UNKNOWN").value_counts()
    st.bar_chart(risk_counts)

if status_column:
    st.subheader("Incident Status Distribution")
    status_counts = df[status_column].fillna("UNKNOWN").value_counts()
    st.bar_chart(status_counts)

st.subheader("Security Incident Records")

if risk_column:
    available_risks = sorted(
        df[risk_column].fillna("UNKNOWN").astype(str).unique()
    )
    selected_risk = st.selectbox(
        "Filter by risk level",
        ["ALL"] + available_risks
    )

    if selected_risk != "ALL":
        df = df[
            df[risk_column].fillna("UNKNOWN").astype(str)
            == selected_risk
        ]

st.dataframe(df, use_container_width=True)

st.success("Security event dashboard loaded.")
