
import sys
import json
from pathlib import Path

# Locate the project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_FOLDER = PROJECT_ROOT / "src"
HISTORY_FILE = PROJECT_ROOT / "logs" / "ai_threat_history.json"

# Allow Python to import AI modules from src
if str(SRC_FOLDER) not in sys.path:
    sys.path.insert(0, str(SRC_FOLDER))

from ai_security_engine import analyze_login


def get_ai_prediction(
    failed_attempts,
    login_hour,
    unique_ips,
    login_frequency
):
    """Get an AI-based login threat prediction."""

    try:
        return analyze_login(
            failed_attempts=failed_attempts,
            login_hour=login_hour,
            unique_ips=unique_ips,
            login_frequency=login_frequency
        )
    except Exception as error:
        return {
            "error": str(error)
        }


def get_ai_threat_history():
    """Load previously saved AI threat records."""

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

        return records if isinstance(records, list) else []

    except (json.JSONDecodeError, OSError):
        return []


if __name__ == "__main__":
    print("====================================")
    print(" SENTINELAI DASHBOARD AI CONNECTOR")
    print("====================================")

    result = get_ai_prediction(
        failed_attempts=8,
        login_hour=3,
        unique_ips=4,
        login_frequency=18
    )

    print("\nAI Prediction Result:")
    print(result)

    history = get_ai_threat_history()
    print("\nAI Threat History Records:", len(history))

    print("\nConnector test completed.")

def display_ai_prediction():
    import streamlit as st

    st.subheader("🤖 AI Threat Detection")

    col1, col2 = st.columns(2)

    with col1:
        failed_attempts = st.number_input(
            "Failed Login Attempts",
            min_value=0,
            value=8
        )

        login_hour = st.number_input(
            "Login Hour (0-23)",
            min_value=0,
            max_value=23,
            value=3
        )

    with col2:
        unique_ips = st.number_input(
            "Unique IP Addresses",
            min_value=1,
            value=4
        )

        login_frequency = st.number_input(
            "Login Frequency",
            min_value=0,
            value=18
        )

    if st.button("Analyze Login Activity", type="primary"):
        result = get_ai_prediction(
            failed_attempts,
            login_hour,
            unique_ips,
            login_frequency
        )

        if "error" in result:
            st.error(result["error"])
        else:
            st.write("### AI Analysis Result")

            st.metric("Prediction", result["prediction"])
            st.metric(
                "Attack Probability",
                f'{result["attack_probability"]}%'
            )
            st.metric("Threat Severity", result["severity"])

def display_ai_threat_history():
    import streamlit as st
    import pandas as pd

    st.subheader("📋 AI Threat History")

    history = get_ai_threat_history()

    if not history:
        st.info(
            "No AI threat history available. "
            "Run the AI threat logger to generate records."
        )
        return

    dataframe = pd.DataFrame(history)

    st.metric("Total AI Records", len(dataframe))

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True
    )

def display_ai_analytics():
    import streamlit as st
    import pandas as pd
    import plotly.express as px

    st.subheader("📊 AI Threat Analytics")

    history = get_ai_threat_history()

    if not history:
        st.info("No AI analytics data available yet.")
        return

    dataframe = pd.DataFrame(history)

    if "severity" not in dataframe.columns:
        st.warning("Severity information is missing.")
        return

    severity_counts = (
        dataframe["severity"]
        .fillna("UNKNOWN")
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = ["Severity", "Count"]

    figure = px.bar(
        severity_counts,
        x="Severity",
        y="Count",
        title="AI Threat Severity Distribution",
        color="Severity",
        color_discrete_map={
            "CRITICAL": "#ff1744",
            "HIGH": "#ff9100",
            "MEDIUM": "#ffd600",
            "LOW": "#00e676",
            "UNKNOWN": "#90a4ae"
        }
    )

    figure.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220"
    )

    st.plotly_chart(figure, use_container_width=True)

    if "attack_probability" in dataframe.columns:
        st.subheader("Attack Probability History")

        probability_chart = px.line(
            dataframe,
            y="attack_probability",
            markers=True,
            title="AI Attack Probability Trend"
        )

        probability_chart.update_layout(
            template="plotly_dark",
            yaxis_title="Attack Probability (%)"
        )

        st.plotly_chart(
            probability_chart,
            use_container_width=True
        )

def display_ai_threat_filter():
    import streamlit as st
    import pandas as pd

    st.subheader("🔎 AI Threat Filters")

    history = get_ai_threat_history()

    if not history:
        st.info("No AI threat records available for filtering.")
        return

    dataframe = pd.DataFrame(history)

    if "severity" not in dataframe.columns:
        st.warning("Severity information is missing.")
        return

    severity_options = sorted(
        dataframe["severity"].dropna().unique().tolist()
    )

    selected_severity = st.multiselect(
        "Select Threat Severity",
        options=severity_options,
        default=severity_options
    )

    filtered_data = dataframe[
        dataframe["severity"].isin(selected_severity)
    ]

    st.write(f"Matching records: {len(filtered_data)}")

    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )
