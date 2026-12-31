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
    page_title="SentinelAI IP Analytics",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 SentinelAI IP Security Analytics")
st.caption("IP-Based Security Activity Monitoring")

if not REPORT_FILE.exists():
    st.error("Security summary report not found.")
    st.stop()

try:
    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
except (json.JSONDecodeError, OSError) as error:
    st.error(f"Unable to load report: {error}")
    st.stop()

ip_statistics = data.get("ip_event_statistics", {})

total_ips = len(ip_statistics)
total_events = sum(ip_statistics.values())

col1, col2 = st.columns(2)

col1.metric("Unique IP Addresses", total_ips)
col2.metric("Total IP-Associated Events", total_events)

st.divider()

st.subheader("IP Activity Chart")

if ip_statistics:
    st.bar_chart(ip_statistics)

    st.subheader("IP Security Event Table")

    table_data = [
        {
            "IP Address": ip,
            "Event Count": count
        }
        for ip, count in ip_statistics.items()
    ]

    st.dataframe(
        table_data,
        use_container_width=True
    )

    highest_ip = max(
        ip_statistics,
        key=ip_statistics.get
    )

    st.info(
        f"Most active IP: {highest_ip} "
        f"({ip_statistics[highest_ip]} events)"
    )

else:
    st.info("No IP security statistics available.")

st.caption(
    "IP activity counts are based on recorded security incidents."
)