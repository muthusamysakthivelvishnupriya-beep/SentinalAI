
import sys
import json
import socket
from pathlib import Path
from datetime import datetime

import streamlit as st
import psutil
import pandas as pd
import plotly.express as px

from streamlit_autorefresh import st_autorefresh


# ==================================================
# PROJECT CONFIGURATION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.report_exporter import export_csv, export_pdf


st.set_page_config(
    page_title="SentinelAI | Cyber Defense Center",
    page_icon="🛡️",
    layout="wide"
)


# ==================================================
# FILE PATHS
# ==================================================

ALERT_FILE = PROJECT_ROOT / "logs" / "security_alerts.json"
NETWORK_FILE = PROJECT_ROOT / "logs" / "network_events.json"
SCENARIO_FILE = PROJECT_ROOT / "data" / "attack_test_scenarios.json"


# ==================================================
# AUTO REFRESH
# ==================================================

refresh_interval = st.sidebar.selectbox(
    "Dashboard Refresh Interval",
    [5, 10, 15, 30, 60],
    index=2
)

st_autorefresh(
    interval=refresh_interval * 1000,
    key="sentinelai_auto_refresh"
)


# ==================================================
# DESIGN
# ==================================================

st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: #e8f4ff;
}

[data-testid="stMetric"] {
    background: #10243b;
    border: 1px solid #087fbd;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #8bdcff;
}

[data-testid="stMetricValue"] {
    color: white;
}

h1, h2, h3 {
    color: #39c8ff !important;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# DATA LOADERS
# ==================================================

def load_json_list(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


# Load existing stored alerts
real_alerts = load_json_list(ALERT_FILE)

# Load simulated attack scenarios
simulated_scenarios = load_json_list(SCENARIO_FILE)

# Normalize stored alerts
normalized_real_alerts = []

for item in real_alerts:

    if not isinstance(item, dict):
        continue

    alert = item.copy()

    alert["severity"] = str(
        alert.get("severity", "UNKNOWN")
    ).upper()

    alert["ip_address"] = alert.get(
        "ip_address",
        alert.get("ip", "Unknown IP")
    )

    alert["timestamp"] = (
        alert.get("timestamp")
        or alert.get("generated_at", "")
    )

    alert["message"] = alert.get(
        "message",
        alert.get("name", "Stored security alert")
    )

    alert.setdefault("test_status", "STORED ALERT")

    normalized_real_alerts.append(alert)


# Normalize simulated scenarios
normalized_simulated_alerts = []

for item in simulated_scenarios:

    if not isinstance(item, dict):
        continue

    normalized_simulated_alerts.append({

        "scenario_id": item.get(
            "scenario_id",
            "UNKNOWN"
        ),

        "timestamp": item.get(
            "generated_at",
            ""
        ),

        "severity": str(
            item.get("severity", "UNKNOWN")
        ).upper(),

        "ip_address": item.get(
            "ip_address",
            "Unknown IP"
        ),

        "message": item.get(
            "name",
            "Simulated security event"
        ),

        "event_type": item.get(
            "event_type",
            "unknown"
        ),

        "failed_attempts": item.get(
            "failed_attempts",
            0
        ),

        "test_status": "SIMULATED"

    })


# Combine both sources
alerts = (
    normalized_real_alerts
    + normalized_simulated_alerts
)

network_events = load_json_list(NETWORK_FILE)

if normalized_real_alerts and normalized_simulated_alerts:
    data_source = "STORED ALERTS + SIMULATED TEST DATA"

elif normalized_real_alerts:
    data_source = "STORED ALERTS"

elif normalized_simulated_alerts:
    data_source = "SIMULATED TEST DATA"

else:
    data_source = "NO ALERT DATA"


# ==================================================
# SYSTEM MONITORING
# ==================================================

cpu = psutil.cpu_percent(interval=1)

memory = psutil.virtual_memory()

disk = psutil.disk_usage(PROJECT_ROOT.anchor)

network_stats = psutil.net_io_counters()

sent_mb = round(
    network_stats.bytes_sent / (1024 * 1024), 2
)

received_mb = round(
    network_stats.bytes_recv / (1024 * 1024), 2
)


# ==================================================
# ALERT STATISTICS
# ==================================================

def count_severity(severity):

    return sum(
        str(alert.get("severity", "")).upper() == severity
        for alert in alerts
    )


critical = count_severity("CRITICAL")
high = count_severity("HIGH")
medium = count_severity("MEDIUM")
low = count_severity("LOW")
safe = count_severity("SAFE")


# ==================================================
# NETWORK CONNECTIONS
# ==================================================

connection_rows = []

try:

    connections = psutil.net_connections(kind="inet")

    for conn in connections:

        local_ip = conn.laddr.ip if conn.laddr else "N/A"
        local_port = conn.laddr.port if conn.laddr else "N/A"

        remote_ip = conn.raddr.ip if conn.raddr else "N/A"
        remote_port = conn.raddr.port if conn.raddr else "N/A"

        protocol = (
            "TCP" if conn.type == socket.SOCK_STREAM
            else "UDP" if conn.type == socket.SOCK_DGRAM
            else "OTHER"
        )

        connection_rows.append({
            "Protocol": protocol,
            "Local IP": local_ip,
            "Local Port": local_port,
            "Remote IP": remote_ip,
            "Remote Port": remote_port,
            "Status": conn.status or "N/A"
        })

except (psutil.AccessDenied, OSError):

    pass


connection_df = pd.DataFrame(
    connection_rows,
    columns=[
        "Protocol",
        "Local IP",
        "Local Port",
        "Remote IP",
        "Remote Port",
        "Status"
    ]
)


# ==================================================
# SECURITY RISK SCORE
# ==================================================

def calculate_risk_score():

    score = 0

    score += min(critical * 25, 50)
    score += min(high * 10, 20)

    if cpu >= 90:
        score += 10
    elif cpu >= 80:
        score += 5

    if memory.percent >= 90:
        score += 10
    elif memory.percent >= 80:
        score += 5

    if len(connection_rows) > 100:
        score += 10
    elif len(connection_rows) > 50:
        score += 5

    return min(score, 100)


risk_score = calculate_risk_score()

if risk_score >= 75:

    risk_level = "CRITICAL"
    risk_color = "#ff3333"

elif risk_score >= 50:

    risk_level = "HIGH"
    risk_color = "#ff8c42"

elif risk_score >= 25:

    risk_level = "MODERATE"
    risk_color = "#f5d547"

else:

    risk_level = "LOW"
    risk_color = "#35c77b"


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🛡️ SENTINELAI")

st.sidebar.caption("CYBER DEFENSE COMMAND CENTER")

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

st.sidebar.metric(
    "Security Risk",
    f"{risk_score}/100"
)

st.sidebar.caption(f"Risk level: {risk_level}")

st.sidebar.markdown("---")

st.sidebar.caption("SentinelAI | Security Operations")


# ==================================================
# PAGE HEADER
# ==================================================

page_details = {

    "🏠 Overview": (
        "OVERVIEW",
        "Security score and system health monitoring"
    ),

    "🚨 Threat Intelligence": (
        "THREAT INTELLIGENCE",
        "Security alerts and threat analytics"
    ),

    "🌐 Network Monitor": (
        "NETWORK MONITOR",
        "Live network connections and activity"
    ),

    "🕒 Event Timeline": (
        "EVENT TIMELINE",
        "Security event history and investigation"
    ),

    "📁 Reports": (
        "SECURITY REPORT CENTER",
        "Generate and download security reports"
    )
}

page_title, page_description = page_details[selected_page]

st.title("🛡️ SENTINELAI")

st.subheader(page_title)

st.caption(page_description)

st.caption(
    "Last updated: "
    + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)

if st.button("🔄 Refresh Dashboard"):
    st.rerun()

st.markdown("---")

st.caption(f"Data source: {data_source}")

if normalized_simulated_alerts:

    st.warning(
        "DEMONSTRATION MODE: Simulated attack scenarios are "
        "included alongside stored alerts. Simulated records "
        "are test data, not confirmed real attacks."
    )

elif normalized_real_alerts:

    st.success("Displaying stored security alert records.")

else:

    st.info("No security alert records are currently available.")


# ==================================================
# PAGE 1: OVERVIEW
# ==================================================

if selected_page == "🏠 Overview":

    st.subheader("📊 THREAT OVERVIEW")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("TOTAL ALERTS", len(alerts))
    c2.metric("CRITICAL", critical)
    c3.metric("HIGH", high)

    c4.metric(
        "SYSTEM STATUS",
        "WARNING"
        if cpu >= 80 or memory.percent >= 80
        else "ONLINE"
    )

    st.markdown("---")

    st.subheader("🛡️ SECURITY RISK INDICATOR")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "SECURITY RISK SCORE",
            f"{risk_score}/100"
        )

        st.markdown(
            f"""
            <div style="
                background-color:{risk_color};
                padding:12px;
                border-radius:10px;
                text-align:center;
                color:white;
                font-weight:bold;
                font-size:20px;">
                {risk_level} RISK
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.progress(risk_score / 100)

        st.write(f"Critical alerts: {critical}")
        st.write(f"High alerts: {high}")
        st.write(f"Medium alerts: {medium}")
        st.write(f"Low alerts: {low}")
        st.write(f"CPU usage: {cpu}%")
        st.write(f"RAM usage: {memory.percent}%")
        st.write(
            f"Network connections: {len(connection_rows)}"
        )

    st.caption(
        "The risk score is a project-defined heuristic. "
        "It includes simulated alerts when those records are loaded "
        "and is not a validated security assessment."
    )

    st.markdown("---")

    st.subheader("💻 LIVE SYSTEM HEALTH")

    a, b, c = st.columns(3)

    a.metric("CPU USAGE", f"{cpu}%")
    b.metric("RAM USAGE", f"{memory.percent}%")
    c.metric("DISK USAGE", f"{disk.percent}%")

    st.markdown("---")

    st.subheader("🚨 RECENT SECURITY ALERTS")

    if alerts:

        for alert in reversed(alerts[-5:]):

            status = alert.get(
                "test_status",
                "STORED ALERT"
            )

            st.write(
                f"**{str(alert.get('severity', 'UNKNOWN')).upper()}** | "
                f"{alert.get('ip_address', 'Unknown IP')} | "
                f"{alert.get('message', 'No description')} | "
                f"_{status}_"
            )

    else:

        st.info("No security alerts available.")


# ==================================================
# PAGE 2: THREAT INTELLIGENCE
# ==================================================

elif selected_page == "🚨 Threat Intelligence":

    st.subheader("📊 THREAT ANALYTICS")

    severity_order = [
        "CRITICAL",
        "HIGH",
        "MEDIUM",
        "LOW",
        "SAFE"
    ]

    chart_data = pd.DataFrame({
        "Severity": severity_order,
        "Alerts": [
            count_severity(s)
            for s in severity_order
        ]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            chart_data,
            x="Severity",
            y="Alerts",
            title="Alert Severity Distribution",
            color="Severity"
        )

        fig.update_layout(template="plotly_dark")

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        pie_data = chart_data[
            chart_data["Alerts"] > 0
        ]

        if not pie_data.empty:

            fig2 = px.pie(
                pie_data,
                names="Severity",
                values="Alerts",
                title="Threat Composition",
                hole=0.4
            )

            fig2.update_layout(template="plotly_dark")

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        else:

            st.info("No alert data available.")

    st.markdown("---")

    st.subheader("🔎 ALERT SEARCH AND FILTER")

    search_ip = st.text_input(
        "Search by IP address",
        placeholder="Enter IP address..."
    )

    search_message = st.text_input(
        "Search alert message",
        placeholder="Enter a keyword..."
    )

    severity_options = [
        "ALL",
        "CRITICAL",
        "HIGH",
        "MEDIUM",
        "LOW",
        "SAFE",
        "UNKNOWN"
    ]

    selected_severity = st.selectbox(
        "Filter by severity",
        severity_options
    )

    filtered_alerts = []

    for alert in alerts:

        ip = str(alert.get("ip_address", ""))

        message = str(alert.get("message", ""))

        severity = str(
            alert.get("severity", "UNKNOWN")
        ).upper()

        ip_matches = (
            search_ip.strip().lower() in ip.lower()
        )

        message_matches = (
            search_message.strip().lower()
            in message.lower()
        )

        severity_matches = (
            selected_severity == "ALL"
            or selected_severity == severity
        )

        if ip_matches and message_matches and severity_matches:
            filtered_alerts.append(alert)

    st.write(
        f"Matching alerts: **{len(filtered_alerts)}**"
    )

    if filtered_alerts:

        st.dataframe(
            pd.DataFrame(filtered_alerts),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No matching alerts found.")

    st.markdown("---")

    st.subheader("🚨 RECENT THREAT ACTIVITY")

    if alerts:

        for alert in reversed(alerts[-10:]):

            st.write(
                f"**{str(alert.get('severity', 'UNKNOWN')).upper()}** | "
                f"{alert.get('ip_address', 'Unknown IP')} | "
                f"{alert.get('message', 'No description')} | "
                f"_{alert.get('test_status', 'STORED ALERT')}_"
            )

    else:

        st.info("No threat activity recorded.")


# ==================================================
# PAGE 3: NETWORK MONITOR
# ==================================================

elif selected_page == "🌐 Network Monitor":

    st.subheader("🌐 NETWORK STATISTICS")

    a, b, c = st.columns(3)

    a.metric("DATA SENT", f"{sent_mb} MB")
    b.metric("DATA RECEIVED", f"{received_mb} MB")
    c.metric("RECORDED EVENTS", len(network_events))

    st.caption(
        "Traffic totals are cumulative since system startup."
    )

    st.markdown("---")

    st.subheader("🔍 LIVE NETWORK CONNECTIONS")

    if not connection_df.empty:

        established = sum(
            connection_df["Status"] == "ESTABLISHED"
        )

        listening = sum(
            connection_df["Status"] == "LISTEN"
        )

        a, b, c = st.columns(3)

        a.metric("TOTAL CONNECTIONS", len(connection_df))
        b.metric("ESTABLISHED", established)
        c.metric("LISTENING PORTS", listening)

        st.dataframe(
            connection_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        st.subheader("📈 NETWORK VISUALIZATION")

        left, right = st.columns(2)

        with left:

            protocol_data = (
                connection_df["Protocol"]
                .value_counts()
                .reset_index()
            )

            protocol_data.columns = [
                "Protocol",
                "Connections"
            ]

            fig = px.pie(
                protocol_data,
                names="Protocol",
                values="Connections",
                title="Protocol Distribution",
                hole=0.4
            )

            fig.update_layout(template="plotly_dark")

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            status_data = (
                connection_df["Status"]
                .value_counts()
                .reset_index()
            )

            status_data.columns = [
                "Status",
                "Connections"
            ]

            fig2 = px.bar(
                status_data,
                x="Status",
                y="Connections",
                title="Connection Status Analysis"
            )

            fig2.update_layout(template="plotly_dark")

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    else:

        st.info("No accessible network connections found.")

    st.markdown("---")

    st.subheader("📂 RECORDED NETWORK EVENTS")

    if network_events:

        st.dataframe(
            pd.DataFrame(network_events).tail(20),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No recorded network events available.")

    st.caption(
        "Connection counts and states are monitoring information; "
        "they do not independently establish malicious activity."
    )


# ==================================================
# PAGE 4: EVENT TIMELINE
# ==================================================

elif selected_page == "🕒 Event Timeline":

    st.subheader("🕒 SECURITY EVENT HISTORY")

    timeline_rows = []

    for alert in alerts:

        timeline_rows.append({

            "Timestamp": (
                alert.get("timestamp")
                or alert.get("generated_at", "")
            ),

            "Severity": str(
                alert.get("severity", "UNKNOWN")
            ).upper(),

            "Source IP": alert.get(
                "ip_address",
                "Unknown IP"
            ),

            "Event": alert.get(
                "message",
                "No description"
            ),

            "Status": alert.get(
                "test_status",
                "STORED ALERT"
            )
        })

    if timeline_rows:

        timeline_df = pd.DataFrame(timeline_rows)

        timeline_df["Parsed Time"] = pd.to_datetime(
            timeline_df["Timestamp"],
            errors="coerce",
            utc=True
        )

        timeline_df = timeline_df.dropna(
            subset=["Parsed Time"]
        ).sort_values(
            "Parsed Time",
            ascending=False
        )

        if not timeline_df.empty:

            timeline_df["Timestamp"] = (
                timeline_df["Parsed Time"]
                .dt.strftime("%d-%m-%Y %H:%M:%S UTC")
            )

            timeline_df = timeline_df.drop(
                columns=["Parsed Time"]
            )

            st.dataframe(
                timeline_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No valid event timestamps available.")

    else:

        st.info("No security events available.")

    st.markdown("---")

    st.subheader("📊 EVENT SEVERITY SUMMARY")

    if alerts:

        severity_summary = pd.DataFrame({

            "Severity": [
                "CRITICAL",
                "HIGH",
                "MEDIUM",
                "LOW",
                "SAFE"
            ],

            "Count": [
                count_severity(s)
                for s in [
                    "CRITICAL",
                    "HIGH",
                    "MEDIUM",
                    "LOW",
                    "SAFE"
                ]
            ]
        })

        fig = px.bar(
            severity_summary,
            x="Severity",
            y="Count",
            title="Security Event Summary",
            color="Severity"
        )

        fig.update_layout(template="plotly_dark")

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info("No event statistics available.")


# ==================================================
# PAGE 5: REPORTS
# ==================================================

elif selected_page == "📁 Reports":

    st.subheader("📁 SECURITY REPORT EXPORT CENTER")

    st.write(
        f"Available security records: **{len(alerts)}**"
    )

    st.caption(f"Data source: {data_source}")

    st.markdown("---")

    st.write(
        "Generate reports using the security alerts "
        "currently available in the project."
    )

    col1, col2 = st.columns(2)

    with col1:

        csv_file = export_csv(alerts)

        with open(csv_file, "rb") as file:

            st.download_button(
                label="📥 Download CSV Report",
                data=file,
                file_name=csv_file.name,
                mime="text/csv",
                key="download_csv_report"
            )

    with col2:

        pdf_file = export_pdf(alerts)

        with open(pdf_file, "rb") as file:

            st.download_button(
                label="📄 Download PDF Report",
                data=file,
                file_name=pdf_file.name,
                mime="application/pdf",
                key="download_pdf_report"
            )

    st.markdown("---")

    st.subheader("📊 REPORT SUMMARY")

    a, b, c = st.columns(3)

    a.metric("TOTAL ALERTS", len(alerts))
    b.metric("CRITICAL ALERTS", critical)
    c.metric("HIGH ALERTS", high)

    st.caption(
        "Reports contain stored and simulated alert records. "
        "Simulated records are not independently verified incidents."
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.caption(
    "SENTINELAI | CYBER DEFENSE COMMAND CENTER | VERSION 1.0"
)
