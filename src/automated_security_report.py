
import json
from pathlib import Path
from collections import Counter
from datetime import datetime

EVENT_FILE = Path("logs/security_event_history.json")
REPORT_FILE = Path("reports/automated_security_report.txt")


def generate_security_report():

    print("\n====================================")
    print(" SENTINELAI AUTOMATED SECURITY REPORT")
    print("====================================")

    if not EVENT_FILE.exists():
        print("Security event history not found!")
        return

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read event history:", error)
        return

    if not isinstance(records, list):
        print("Invalid event history format!")
        return

    severity_counts = Counter(
        record.get("risk_level", "UNKNOWN")
        for record in records
    )

    unique_ips = {
        record.get("ip_address", "Unknown")
        for record in records
    }

    report = [
        "SENTINELAI SECURITY MONITORING REPORT",
        "=" * 45,
        f"Generated: {datetime.now().isoformat()}",
        "",
        f"Total security events: {len(records)}",
        f"Unique IP addresses: {len(unique_ips)}",
        "",
        "RISK DISTRIBUTION",
        "-" * 25
    ]

    for severity, count in severity_counts.items():
        report.append(f"{severity}: {count}")

    report.extend([
        "",
        "AFFECTED IP ADDRESSES",
        "-" * 25
    ])

    for ip in sorted(unique_ips):
        report.append(ip)

    report.extend([
        "",
        "Note: Risk levels are based on project-defined rules.",
        "This report is based on recorded sample login events."
    ])

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            file.write("\n".join(report))

        print("\nSecurity report generated successfully!")
        print("Report location:", REPORT_FILE)

    except OSError as error:
        print("Unable to save report:", error)


if __name__ == "__main__":
    generate_security_report()
