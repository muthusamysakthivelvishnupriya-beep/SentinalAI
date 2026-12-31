
import json
import csv
from pathlib import Path
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet


ALERT_FILE = Path("logs/security_alerts.json")
REPORT_FOLDER = Path("reports")

REPORT_FOLDER.mkdir(exist_ok=True)


def load_alerts():

    if not ALERT_FILE.exists():
        return []

    try:
        with open(ALERT_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def export_csv(alerts):

    filename = REPORT_FOLDER / (
        "security_report_" +
        datetime.now().strftime("%Y%m%d_%H%M%S") +
        ".csv"
    )

    fields = [
        "timestamp",
        "severity",
        "ip_address",
        "message"
    ]

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
            extrasaction="ignore"
        )

        writer.writeheader()

        for alert in alerts:
            writer.writerow({
                field: alert.get(field, "")
                for field in fields
            })

    return filename


def export_pdf(alerts):

    filename = REPORT_FOLDER / (
        "security_report_" +
        datetime.now().strftime("%Y%m%d_%H%M%S") +
        ".pdf"
    )

    document = SimpleDocTemplate(
        str(filename),
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "SENTINELAI - SECURITY REPORT",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "Generated: " +
            datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            f"Total Security Alerts: {len(alerts)}",
            styles["Heading2"]
        )
    )

    severity_counts = {}

    for alert in alerts:

        severity = str(
            alert.get("severity", "UNKNOWN")
        ).upper()

        severity_counts[severity] = (
            severity_counts.get(severity, 0) + 1
        )

    summary_data = [
        ["Severity", "Count"]
    ]

    for severity, count in sorted(severity_counts.items()):
        summary_data.append([severity, str(count)])

    summary_table = Table(
        summary_data,
        colWidths=[180, 100]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#123456")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
        ])
    )

    content.append(summary_table)
    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "Security Alert Details",
            styles["Heading2"]
        )
    )

    table_data = [
        ["Timestamp", "Severity", "IP Address", "Message"]
    ]

    for alert in alerts:

        table_data.append([
            str(alert.get("timestamp", ""))[:25],
            str(alert.get("severity", "UNKNOWN"))[:15],
            str(alert.get("ip_address", ""))[:20],
            str(alert.get("message", ""))[:60]
        ])

    if len(table_data) == 1:
        table_data.append(["No alerts", "-", "-", "-"])

    alert_table = Table(
        table_data,
        colWidths=[115, 65, 85, 190],
        repeatRows=1
    )

    alert_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#123456")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("PADDING", (0, 0), (-1, -1), 5),
        ])
    )

    content.append(alert_table)

    document.build(content)

    return filename


if __name__ == "__main__":

    alerts = load_alerts()

    csv_file = export_csv(alerts)
    pdf_file = export_pdf(alerts)

    print("Security reports generated successfully!")
    print("CSV:", csv_file)
    print("PDF:", pdf_file)
