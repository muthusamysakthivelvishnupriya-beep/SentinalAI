import sys
import json
from pathlib import Path

import streamlit as st
import plotly.express as px
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ANALYTICS_FILE = PROJECT_ROOT / "logs" / "dashboard_analytics.json"

st.set_page_config(
    page_title="SentinelAI | Security Operations Center",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #08111f;
    color: #e5efff;
}

h1, h2, h3 {
    color: #38bdf8 !important;
}

[data-testid="stMetric"] {
    background: #111f33;
    padding: 18px;
    border: 1px solid #1e3a5f;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #38bdf8;
}

section[data-testid="stSidebar"] {
    background-color: #101d30;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #1e3a5f;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD ANALYTICS ----------------

def load_analytics():

    if not ANALYTICS_FILE.exists():
        return None

    try:
        with open(ANALYTICS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


data = load_analytics()


# ---------------- HEADER ----------------

st.title("🛡️ SentinelAI")
st.subheader("Advanced Security Operations Center")

st.caption("AI Threat Analysis | Threat Intelligence | Incident Management")

st.divider()


if data is None:

    st.error("Dashboard analytics data not found.")
    st.info(
        "Run: python dashboard/dashboard_analytics_engine.py"
    )
    st.stop()


ai = data["ai_analytics"]
ti = data["threat_intelligence_analytics"]
incidents = data["incident_analytics"]
notifications = data["notification_analytics"]


# ---------------- TOP METRICS ----------------

st.markdown("### Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "AI Records",
    ai["total_records"]
)

col2.metric(
    "Threat Intelligence",
    ti["total_records"]
)

col3.metric(
    "Security Incidents",
    incidents["total_incidents"]
)

col4.metric(
    "Notifications",
    notifications["total_notifications"]
)

st.divider()


# ---------------- AI ANALYTICS ----------------

st.markdown("### 🧠 AI Threat Analytics")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Average AI Risk Score",
        f'{ai["average_risk_score"]}/100'
    )

    risk_data = ai["risk_distribution"]

    if sum(risk_data.values()) > 0:

        df = pd.DataFrame(
            list(risk_data.items()),
            columns=["Risk Level", "Count"]
        )

        fig = px.pie(
            df,
            names="Risk Level",
            values="Count",
            hole=0.55,
            title="AI Risk Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#08111f",
            plot_bgcolor="#08111f"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No AI risk distribution data available.")


with col2:

    st.markdown("#### Threat Intelligence Matches")

    st.metric(
        "Database Matches",
        ti["database_matches"]
    )

    st.metric(
        "Unmatched Records",
        ti["unmatched_records"]
    )

    st.metric(
        "Total Threat Records",
        ti["total_records"]
    )


st.divider()


# ---------------- INCIDENT ANALYTICS ----------------

st.markdown("### 🚨 Security Incident Management")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Total Incidents",
        incidents["total_incidents"]
    )

    st.metric(
        "Open Incidents",
        incidents["open_incidents"]
    )


with col2:

    status_data = incidents["status_distribution"]

    if sum(status_data.values()) > 0:

        df = pd.DataFrame(
            list(status_data.items()),
            columns=["Status", "Count"]
        )

        fig = px.bar(
            df,
            x="Status",
            y="Count",
            title="Incident Status Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#08111f",
            plot_bgcolor="#08111f"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No incident status data available.")


st.divider()


# ---------------- NOTIFICATIONS ----------------

st.markdown("### 🔔 Threat Notification Center")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Notifications",
    notifications["total_notifications"]
)

col2.metric(
    "Priority Records",
    notifications["priority_records"]
)

col3.metric(
    "Status Records",
    notifications["status_records"]
)


notification_risks = notifications["risk_distribution"]

if sum(notification_risks.values()) > 0:

    df = pd.DataFrame(
        list(notification_risks.items()),
        columns=["Risk Level", "Count"]
    )

    fig = px.bar(
        df,
        x="Risk Level",
        y="Count",
        title="Notification Risk Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#08111f",
        plot_bgcolor="#08111f"
    )

    st.plotly_chart(fig, use_container_width=True)


st.divider()


# ---------------- SYSTEM INFORMATION ----------------

st.markdown("### 📊 Dashboard Information")

st.write(
    "**Last Analytics Generation:**",
    data.get("generated_at", "Unknown")
)

st.caption(
    "SentinelAI | Advanced Cybersecurity Monitoring Project"
)

st.caption(
    "Risk classifications are project-defined analytical outputs, "
    "not independently verified threat intelligence."
)