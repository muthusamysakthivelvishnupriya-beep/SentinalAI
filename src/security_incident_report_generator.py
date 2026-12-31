
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

STATS_FILE = PROJECT_ROOT / "logs" / "incident_statistics.json"
INCIDENT_FILE = PROJECT_ROOT / "logs" / "prioritized_incidents.json"
REPORT_FILE = PROJECT_ROOT / "reports" / "security_event_report.txt"


def generate_incident_report():

    print("\n======================================")
    print(" SENTINELAI - SECURITY INCIDENT REPORT")
    print("======================================")

    if not STATS_FILE.exists():
        print("Incident statistics file not found!")
        return

    try:
        with open(STATS_FILE, "r", encoding="utf-8") as file:
            statistics = json.load(file)

        incidents = []

        if INCIDENT_FILE.exists():
            with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
                incidents = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read incident data:", error)
        return

    if not isinstance(statistics, dict):
        print("Invalid statistics format!")
        return

    if not isinstance(incidents, list):
        incidents = []

    lines = [
        "=" * 60,
        "             SENTINELAI SECURITY REPORT",
        "               SECURITY EVENT MANAGEMENT",
        "=" * 60,
        "",
        "Generated At: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "",
        "-" * 60,
        "INCIDENT OVERVIEW",
        "-" * 60,
        f"Total Incidents: {statistics.get('total_incidents', 0)}",
        f"Open Incidents: {statistics.get('open_incidents', 0)}",
        "",
        "RISK DISTRIBUTION",
        "-" * 60
    ]

    for level, count in statistics.get(
        "risk_distribution", {}
    ).items():
        lines.append(f"{level}: {count}")

    lines.extend([
        "",
        "PRIORITY DISTRIBUTION",
        "-" * 60
    ])

    for priority, count in statistics.get(
        "priority_distribution", {}
    ).items():
        lines.append(f"Priority {priority}: {count}")

    lines.extend([
        "",
        "INCIDENT DETAILS",
        "-" * 60
    ])

    for incident in incidents:

        if not isinstance(incident, dict):
            continue

        lines.extend([
            "",
            f"Incident ID: {incident.get('incident_id', 'Unknown')}",
            f"IP Address: {incident.get('ip_address', 'Unknown')}",
            f"Risk Level: {incident.get('risk_level', 'Unknown')}",
            f"Priority: {incident.get('priority_number', 'Unknown')}",
            f"Status: {incident.get('incident_status', 'Unknown')}",
            f"Action: {incident.get('recommended_action', 'Unknown')}"
        ])

    lines.extend([
        "",
        "-" * 60,
        "SYSTEM INFORMATION",
        "-" * 60,
        "Project: SentinelAI",
        "Module: Security Event Management",
        "Report Type: Security Incident Summary",
        "",
        "NOTE:",
        "This report is generated from local project event records.",
        "Risk levels and priorities use project-defined rules.",
        "An incident record does not confirm a real-world attack.",
        "",
        "=" * 60,
        "                  END OF REPORT",
        "=" * 60
    ])

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    print("\nSecurity incident report generated successfully!")
    print("Total incidents:", statistics.get("total_incidents", 0))
    print("Saved at:", REPORT_FILE)


if __name__ == "__main__":
    generate_incident_report()
