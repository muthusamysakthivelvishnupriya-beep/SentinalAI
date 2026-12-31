
import streamlit as st


def show_page_header(page_name, description):

    st.title("🛡️ SENTINELAI")

    st.subheader(page_name)

    st.caption(description)

    st.markdown("---")


def show_navigation():

    st.sidebar.title("🛡️ SENTINELAI")

    st.sidebar.caption("CYBER DEFENSE CENTER")

    selected_page = st.sidebar.radio(
        "NAVIGATION",
        [
            "🏠 Overview",
            "🚨 Threat Intelligence",
            "🌐 Network Monitor",
            "🕒 Event Timeline",
            "📁 Reports"
        ]
    )

    st.sidebar.markdown("---")

    st.sidebar.caption(
        "SentinelAI | Security Operations"
    )

    return selected_page
