
from pathlib import Path
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"

st.set_page_config(
    page_title="SentinelAI Report Center",
    page_icon="📊",
    layout="wide"
)

st.title("📊 SentinelAI - Report Center")
st.caption("Security report viewing and downloading")

reports = {
    "CSV Security Report": (
        REPORT_DIR / "sentinelai_security_report.csv",
        "text/csv"
    ),
    "PDF Security Report": (
        REPORT_DIR / "sentinelai_security_report.pdf",
        "application/pdf"
    ),
    "Security Summary": (
        REPORT_DIR / "security_report_summary.txt",
        "text/plain"
    )
}

col1, col2, col3 = st.columns(3)

for column, (name, (path, mime)) in zip(
    [col1, col2, col3],
    reports.items()
):
    with column:
        st.subheader(name)

        if path.exists():
            st.success("Available")
            with open(path, "rb") as file:
                content = file.read()

            st.download_button(
                label=f"Download {name}",
                data=content,
                file_name=path.name,
                mime=mime,
                use_container_width=True
            )
        else:
            st.warning("Report not generated yet.")

st.divider()

st.subheader("Report Directory")

if REPORT_DIR.exists():
    available_files = [
        path.name for path in REPORT_DIR.iterdir()
        if path.is_file()
    ]

    if available_files:
        for filename in sorted(available_files):
            st.write("📄", filename)
    else:
        st.info("No report files available.")
