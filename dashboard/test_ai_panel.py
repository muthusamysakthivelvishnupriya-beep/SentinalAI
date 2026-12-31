
import streamlit as st

from ai_panel import (
    display_ai_prediction,
    display_ai_threat_history,
    display_ai_analytics,
    display_ai_threat_filter
)

st.set_page_config(
    page_title="SentinelAI | AI Security Center",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #07111f, #101d35);
}

.main-title {
    color: #00e5ff;
    font-size: 38px;
    font-weight: 800;
    text-align: center;
}

.subtitle {
    color: #9fb3c8;
    text-align: center;
    font-size: 16px;
}

.section-title {
    color: #00d9ff;
    font-size: 23px;
    font-weight: 700;
}

div[data-testid="stMetric"] {
    background: #14243a;
    border: 1px solid #164e63;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">SENTINELAI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI CYBER DEFENSE COMMAND CENTER</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    '<div class="section-title">🤖 AI Threat Detection</div>',
    unsafe_allow_html=True
)
display_ai_prediction()

st.divider()

st.markdown(
    '<div class="section-title">📊 Threat Analytics</div>',
    unsafe_allow_html=True
)
display_ai_analytics()

st.divider()

st.markdown(
    '<div class="section-title">📋 Security Event History</div>',
    unsafe_allow_html=True
)
display_ai_threat_history()

st.divider()

st.markdown(
    '<div class="section-title">🔎 Threat Investigation</div>',
    unsafe_allow_html=True
)
display_ai_threat_filter()

st.divider()

st.caption(
    "SentinelAI | AI-Assisted Security Monitoring | Development Build"
)
