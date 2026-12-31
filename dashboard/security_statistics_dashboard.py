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
    page_title="SentinelAI Security Statistics",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI Security Statistics")
st.caption("Security Summary and Analytics Dashboard")

if not REPORT_FILE.exists():
    st.error("Security summary report not found.")
    st.info("Run: python reports/security_summary_report.py")
    st.stop()

try:
    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        summary = json.load(file)
except (json.JSONDecodeError, OSError) as error:
    st.error(f"Unable to read report: {error}")
    st.stop()

total = summary.get("total_security_events", 0)
risk_distribution = summary.get("risk_distribution", {})
ip_statistics = summary.get("ip_event_statistics", {})
risk_percentages = summary.get("risk_percentages", {})

st.subheader("Overall Security Statistics")

st.metric("Total Security Events", total)
st.write("Report generated:", summary.get("generated_at", "Unknown"))

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Risk Distribution")

    if risk_distribution:
        st.bar_chart(risk_distribution)
    else:
        st.info("No risk data available.")

with right:
    st.subheader("Risk Percentages")

    if risk_percentages:
        st.bar_chart(risk_percentages)
    else:
        st.info("No risk percentage data available.")

st.divider()

st.subheader("IP-Based Security Statistics")

if ip_statistics:
    st.dataframe(
        [
            {"IP Address": ip, "Event Count": count}
            for ip, count in ip_statistics.items()
        ],
        use_container_width=True
    )
else:
    st.info("No IP statistics available.")

st.success("Security statistics dashboard loaded.")