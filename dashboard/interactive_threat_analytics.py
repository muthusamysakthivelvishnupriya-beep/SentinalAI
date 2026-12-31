import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIRECTORY = PROJECT_ROOT / "dashboard"

sys.path.insert(0, str(DASHBOARD_DIRECTORY))

from ip_threat_analytics import analyze_ip_threats
from risk_distribution_analytics import generate_risk_distribution
from threat_risk_comparison import compare_threat_risks


st.set_page_config(
    page_title="SentinelAI Threat Analytics",
    page_icon="📊",
    layout="wide"
)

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
    padding: 15px;
    border: 1px solid #1e3a5f;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #38bdf8;
}

section[data-testid="stSidebar"] {
    background-color: #101d30;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.title("📊 SentinelAI")
st.subheader("Interactive Threat Analytics Center")

st.caption(
    "IP Risk Analysis | Threat Distribution | Risk Comparison"
)

st.divider()


# ---------------- LOAD DATA ----------------

ip_records = analyze_ip_threats()
risk_data = generate_risk_distribution()
comparison = compare_threat_risks()

if not ip_records:

    st.warning("No valid IP threat records available.")
    st.stop()


df = pd.DataFrame(ip_records)


# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.title("Analytics Filters")

risk_options = ["ALL"] + sorted(
    df["most_common_risk"].dropna().unique().tolist()
)

selected_risk = st.sidebar.selectbox(
    "Select Risk Level",
    risk_options
)

search_ip = st.sidebar.text_input(
    "Search IP Address"
)

filtered_df = df.copy()

if selected_risk != "ALL":

    filtered_df = filtered_df[
        filtered_df["most_common_risk"] == selected_risk
    ]

if search_ip.strip():

    filtered_df = filtered_df[
        filtered_df["ip_address"].str.contains(
            search_ip.strip(),
            case=False,
            na=False
        )
    ]


# ---------------- TOP METRICS ----------------

st.markdown("### Security Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Unique IP Addresses",
    len(ip_records)
)

col2.metric(
    "Filtered IP Records",
    len(filtered_df)
)

col3.metric(
    "Average Risk Score",
    comparison["average_score"]
)

st.divider()


# ---------------- IP RISK TABLE ----------------

st.markdown("### IP-Level Threat Analysis")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# ---------------- RISK DISTRIBUTION ----------------

st.markdown("### Threat Risk Distribution")

distribution = risk_data["risk_distribution"]

if distribution:

    chart_df = pd.DataFrame(
        list(distribution.items()),
        columns=["Risk Level", "Count"]
    )

    fig = px.pie(
        chart_df,
        names="Risk Level",
        values="Count",
        hole=0.5,
        title="AI Threat Classification"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#08111f"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.info("No risk distribution data available.")


# ---------------- SCORE RANGE ANALYSIS ----------------

st.markdown("### Threat Score Range Analysis")

range_data = risk_data["score_distribution"]

range_df = pd.DataFrame(
    list(range_data.items()),
    columns=["Score Range", "Count"]
)

fig = px.bar(
    range_df,
    x="Score Range",
    y="Count",
    title="Threat Score Distribution"
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#08111f"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ---------------- TOP THREATS ----------------

st.markdown("### Highest Risk IP Addresses")

top_threats = df.sort_values(
    by="average_score",
    ascending=False
).head(5)

st.dataframe(
    top_threats,
    use_container_width=True,
    hide_index=True
)


st.divider()

st.caption(
    "SentinelAI | Interactive Cybersecurity Analytics"
)

st.caption(
    "Risk scores are project-defined analytical outputs."
)