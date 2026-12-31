
import json
from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INTELLIGENCE_FILE = PROJECT_ROOT / "logs" / "ip_intelligence_results.json"
PATTERN_FILE = PROJECT_ROOT / "logs" / "malicious_ip_patterns.json"

st.set_page_config(
    page_title="SentinelAI - IP Intelligence",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 SentinelAI - IP Intelligence Dashboard")
st.caption("IP reputation, network classification and threat patterns")

def load_json(path):
    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return None


intelligence = load_json(INTELLIGENCE_FILE)
patterns = load_json(PATTERN_FILE)

if not isinstance(intelligence, list):
    intelligence = []

if not isinstance(patterns, dict):
    patterns = {}

st.divider()

high_count = sum(
    1 for item in intelligence
    if isinstance(item, dict)
    and item.get("risk_level") in ["HIGH", "CRITICAL"]
)

critical_count = sum(
    1 for item in intelligence
    if isinstance(item, dict)
    and item.get("risk_level") == "CRITICAL"
)

col1, col2, col3 = st.columns(3)

col1.metric("Total IP Records", len(intelligence))
col2.metric("High/Critical Risk IPs", high_count)
col3.metric("Critical Risk IPs", critical_count)

st.divider()

st.subheader("IP Intelligence Records")

if intelligence:
    st.dataframe(
        pd.DataFrame(intelligence),
        use_container_width=True
    )
else:
    st.info("No IP intelligence records available.")

st.subheader("Suspicious IP Activity Patterns")

suspicious = patterns.get("suspicious_patterns", [])

if suspicious:
    st.dataframe(
        pd.DataFrame(suspicious),
        use_container_width=True
    )
else:
    st.info("No repeated IP activity patterns found.")

st.subheader("Network Category Distribution")

if intelligence:
    categories = [
        item.get("network_category", "Unknown")
        for item in intelligence
        if isinstance(item, dict)
    ]

    if categories:
        category_counts = pd.Series(categories).value_counts()
        st.bar_chart(category_counts)

st.caption(
    "Classification uses local rules. No external IP reputation "
    "or geolocation service is connected."
)
