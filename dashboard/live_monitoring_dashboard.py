import json
import streamlit as st
from pathlib import Path
from streamlit_autorefresh import st_autorefresh

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"

st.set_page_config(
    page_title="SentinelAI Live Monitoring",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI Live Security Monitoring")
st.caption("Automatic Security Incident Monitoring")

st_autorefresh(interval=5000, key="live_refresh")


def load_events():
    if not LOG_FILE.exists():
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("incidents", [])

    except (json.JSONDecodeError, OSError):
        return []

    return []


events = [
    event for event in load_events()
    if isinstance(event, dict)
]

high = sum(
    str(event.get("severity", "")).upper() in ("HIGH", "CRITICAL")
    for event in events
)

medium = sum(
    str(event.get("severity", "")).upper() == "MEDIUM"
    for event in events
)

low = sum(
    str(event.get("severity", "")).upper() == "LOW"
    for event in events
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", len(events))
col2.metric("High / Critical", high)
col3.metric("Medium", medium)
col4.metric("Low", low)

st.divider()

st.subheader("Latest Security Incidents")

if events:
    latest_events = list(reversed(events[-100:]))

    table_data = [
        {
            "Timestamp": event.get("timestamp", "Unknown"),
            "Severity": event.get("severity", "UNKNOWN"),
            "IP Address": event.get(
                "ip_address",
                event.get("ip", "Unknown")
            ),
            "Message": event.get("message", "No message")
        }
        for event in latest_events
    ]

    st.dataframe(table_data, use_container_width=True)

else:
    st.info("No security incidents available.")

st.caption("Dashboard refresh interval: 5 seconds.")