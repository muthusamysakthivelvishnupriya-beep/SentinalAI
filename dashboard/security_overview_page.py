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
    page_title="SentinelAI Security Overview",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI Security Overview")
st.caption("Advanced Cybersecurity Monitoring Center")

if not REPORT_FILE.exists():
    st.error("Security summary report not found.")
    st.info("Run: python reports/security_summary_report.py")
    st.stop()

try:
    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
except (json.JSONDecodeError, OSError) as error:
    st.error(f"Unable to load report: {error}")
    st.stop()

total = data.get("total_security_events", 0)
risks = data.get("risk_distribution", {})
ips = data.get("ip_event_statistics", {})

high_risk = sum(
    count for level, count in risks.items()
    if level.upper() in ("HIGH", "CRITICAL")
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Security Events", total)
col2.metric("High/Critical Events", high_risk)
col3.metric("Unique IP Addresses", len(ips))

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Risk Distribution")
    if risks:
        st.bar_chart(risks)
    else:
        st.info("No risk data available.")

with right:
    st.subheader("IP Activity")
    if ips:
        st.bar_chart(ips)
    else:
        st.info("No IP activity available.")

st.divider()

st.subheader("Latest Report Information")
st.write("Generated:", data.get("generated_at", "Unknown"))
st.write("Project:", data.get("project", "SentinelAI"))

st.success("Security overview loaded successfully.")