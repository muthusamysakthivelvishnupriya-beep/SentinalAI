import streamlit as st


def create_dashboard_navigation():
    st.sidebar.title("🛡️ SentinelAI")
    st.sidebar.caption("Advanced Security Center")

    pages = [
        "Overview",
        "Threat Analytics",
        "IP Security Statistics",
        "Security Events",
        "Security Reports",
        "System Monitoring"
    ]

    selected_page = st.sidebar.radio(
        "Dashboard Navigation",
        pages
    )

    return selected_page


if __name__ == "__main__":
    selected = create_dashboard_navigation()
    st.title("SentinelAI Dashboard Navigation")
    st.write(f"Selected Section: {selected}")