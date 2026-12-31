import json
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCENARIO_FILE = PROJECT_ROOT / "data" / "attack_test_scenarios.json"
ANALYSIS_FILE = PROJECT_ROOT / "reports" / "attack_scenario_analysis.json"
COMPARISON_FILE = PROJECT_ROOT / "reports" / "attack_detection_comparison.json"

st.set_page_config(
    page_title="SentinelAI Attack Testing",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI - Attack Scenario Testing")
st.caption("Synthetic security scenario analysis and detection results")


def load_json(path):
    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return None


scenarios = load_json(SCENARIO_FILE)
analysis = load_json(ANALYSIS_FILE)
comparison = load_json(COMPARISON_FILE)

if isinstance(scenarios, list):
    total = len(scenarios)
else:
    total = 0

col1, col2, col3 = st.columns(3)

col1.metric("Test Scenarios", total)

col2.metric(
    "Repeated Login Detections",
    comparison.get("repeated_login_detections", 0)
    if isinstance(comparison, dict) else 0
)

col3.metric(
    "Suspicious Activity Detections",
    comparison.get("suspicious_activity_detections", 0)
    if isinstance(comparison, dict) else 0
)

st.divider()

st.subheader("Scenario Records")

if scenarios:
    st.dataframe(scenarios, use_container_width=True)
else:
    st.warning("Scenario data not found. Run the scenario generator.")

st.subheader("Severity Distribution")

if isinstance(analysis, dict):
    severity = analysis.get("severity_distribution", {})
    if severity:
        st.bar_chart(severity)
    else:
        st.info("No severity data available.")
else:
    st.info("Run the scenario analyzer first.")

st.subheader("Detection Comparison")

if isinstance(comparison, dict):
    results = comparison.get("comparison_results", [])
    if results:
        st.dataframe(results, use_container_width=True)
    else:
        st.info("No comparison results available.")
else:
    st.info("Run the detection comparison engine first.")

st.caption(
    "All scenarios are synthetic. Detection results reflect predefined rules, "
    "not verified real-world attack detection."
)