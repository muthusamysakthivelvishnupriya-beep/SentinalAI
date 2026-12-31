import json
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

HEALTH_FILE = PROJECT_ROOT / "reports" / "system_health_report.json"
SUMMARY_FILE = PROJECT_ROOT / "reports" / "unified_security_summary.json"
FILE_SUMMARY = PROJECT_ROOT / "reports" / "system_file_summary.json"

st.set_page_config(
    page_title="SentinelAI Integration",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelAI - System Integration Dashboard")
st.caption("Unified security monitoring overview")

def load_json(path):
    if not path.exists():
        return {}

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}

health = load_json(HEALTH_FILE)
summary = load_json(SUMMARY_FILE)
file_summary = load_json(FILE_SUMMARY)

st.subheader("System Health")

status = health.get("overall_status", "NOT AVAILABLE")
st.metric("Overall Status", status)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Healthy Directories",
    health.get("healthy_directories", 0)
)

col2.metric(
    "Total Security Records",
    summary.get("total_records", 0)
)

col3.metric(
    "Tracked Folders",
    sum(
        1 for details in file_summary.values()
        if isinstance(details, dict) and details.get("exists")
    )
)

st.divider()

st.subheader("Threat Severity Summary")

severity_counts = summary.get("severity_counts", {})

if severity_counts:
    st.bar_chart(severity_counts)
else:
    st.info("No severity summary available yet.")

st.subheader("Directory Health")

directory_status = health.get("directory_status", {})

if directory_status:
    st.dataframe(
        [
            {"Directory": name, "Status": value}
            for name, value in directory_status.items()
        ],
        use_container_width=True
    )
else:
    st.warning("Run the system health monitor first.")

st.subheader("System File Inventory")

if file_summary:
    st.dataframe(
        [
            {
                "Folder": folder,
                "Exists": details.get("exists"),
                "Python Files": details.get("python_files", 0),
                "JSON Files": details.get("json_files", 0)
            }
            for folder, details in file_summary.items()
        ],
        use_container_width=True
    )
else:
    st.info("Run the central file manager first.")

st.caption("Dashboard data comes from locally generated JSON reports.")