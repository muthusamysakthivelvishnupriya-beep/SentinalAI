
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_EXPORT_SETTINGS = {
    "report_directory": PROJECT_ROOT / "reports",
    "csv_filename": "sentinelai_security_report.csv",
    "pdf_filename": "sentinelai_security_report.pdf",
    "supported_formats": ["CSV", "PDF"],
    "include_timestamp": True,
    "encoding": "utf-8"
}

if __name__ == "__main__":
    REPORT_EXPORT_SETTINGS["report_directory"].mkdir(
        parents=True, exist_ok=True
    )

    print("SentinelAI Report Export Configuration")
    print("Report Directory:", REPORT_EXPORT_SETTINGS["report_directory"])
    print("CSV File:", REPORT_EXPORT_SETTINGS["csv_filename"])
    print("PDF File:", REPORT_EXPORT_SETTINGS["pdf_filename"])
    print("Configuration loaded successfully.")
