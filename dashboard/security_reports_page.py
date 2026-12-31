import json
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIRECTORY = PROJECT_ROOT / "reports"

st.set_page_config(
    page_title="SentinelAI Security Reports",
    page_icon="📄",
    layout="wide"
)

st.title("📄 SentinelAI Security Reports")
st.caption("Security Report Management Center")

json_files = sorted(REPORT_DIRECTORY.glob("*.json"))

if not json_files:
    st.warning("No JSON reports found.")
    st.stop()

report_names = [file.name for file in json_files]

selected_report = st.selectbox(
    "Select Security Report",
    report_names
)

report_path = REPORT_DIRECTORY / selected_report

try:
    with open(report_path, "r", encoding="utf-8") as file:
        report_data = json.load(file)

    st.subheader("Report Preview")

    st.json(report_data)

    with open(report_path, "rb") as file:
        report_bytes = file.read()

    st.download_button(
        label="Download JSON Report",
        data=report_bytes,
        file_name=selected_report,
        mime="application/json"
    )

    st.success("Report loaded successfully.")

except (json.JSONDecodeError, OSError) as error:
    st.error(f"Unable to load report: {error}")

st.divider()

st.subheader("Available Reports")

for report in json_files:
    st.write(f"📄 {report.name}")