
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SUMMARY_FILE = PROJECT_ROOT / "logs" / "notification_summary.json"
REPORT_FILE = PROJECT_ROOT / "reports" / "notification_report.txt"


def generate_notification_report():

    print("\n======================================")
    print(" SENTINELAI - NOTIFICATION REPORT")
    print("======================================")

    if not SUMMARY_FILE.exists():
        print("Notification summary not found!")
        return

    try:
        with open(SUMMARY_FILE, "r", encoding="utf-8") as file:
            summary = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read summary:", error)
        return

    if not isinstance(summary, dict):
        print("Invalid summary format!")
        return

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "=" * 55,
        "              SENTINELAI SECURITY REPORT",
        "             AUTOMATED THREAT NOTIFICATIONS",
        "=" * 55,
        "",
        "Generated At: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "",
        "-" * 55,
        "NOTIFICATION OVERVIEW",
        "-" * 55,
        f"Total Notifications: {summary.get('total_notifications', 0)}",
        "",
        "RISK LEVEL DISTRIBUTION",
        "-" * 55
    ]

    for level, count in summary.get(
        "risk_level_distribution", {}
    ).items():
        lines.append(f"{level}: {count}")

    lines.extend([
        "",
        "NOTIFICATION STATUS",
        "-" * 55
    ])

    for status, count in summary.get(
        "status_distribution", {}
    ).items():
        lines.append(f"{status}: {count}")

    lines.extend([
        "",
        "-" * 55,
        "SYSTEM INFORMATION",
        "-" * 55,
        "Project: SentinelAI",
        "Module: Automated Threat Notification System",
        "Report Type: Notification Summary",
        "",
        "NOTE:",
        "This report is generated from locally recorded project data.",
        "Notification status does not confirm external delivery.",
        "Risk classifications are based on project-defined rules.",
        "",
        "=" * 55,
        "                 END OF REPORT",
        "=" * 55
    ])

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    print("\nNotification report generated successfully!")
    print("Saved at:", REPORT_FILE)


if __name__ == "__main__":
    generate_notification_report()
