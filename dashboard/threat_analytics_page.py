import json
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_FILE = (
    PROJECT_ROOT
    / "reports"
    / "sentinelai_final_security_summary.json"
)

st.set_page_config(
    page_title="SentinelAI Threat Analytics",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 SentinelAI Threat Analytics")
st.caption("Threat Severity and Risk Analysis")

if not REPORT_FILE.exists():
    st.error("Security summary report not found.")
    st.stop()

try:
    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
except (json.JSONDecodeError, OSError) as error:
    st.error(f"Unable to load report: {error}")
    st.stop()

risks = data.get("risk_distribution", {})
percentages = data.get("risk_percentages", {})

total = data.get("total_security_events", 0)

high = risks.get("HIGH", 0) + risks.get("CRITICAL", 0)
medium = risks.get("MEDIUM", 0)
low = risks.get("LOW", 0)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total)
col2.metric("High/Critical", high)
col3.metric("Medium Risk", medium)
col4.metric("Low Risk", low)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Threat Severity Distribution")
    if risks:
        st.bar_chart(risks)
    else:
        st.info("No severity data available.")

with right:
    st.subheader("Threat Risk Percentages")
    if percentages:
        st.bar_chart(percentages)
    else:
        st.info("No percentage data available.")

st.divider()

st.subheader("Threat Analytics Details")

for level, count in risks.items():
    percentage = percentages.get(level, 0)
    st.write(
        f"**{level}:** {count} events "
        f"({percentage}%)"
    )

st.caption(
    "Risk categories and scores are based on SentinelAI's "
    "configured detection rules."
)