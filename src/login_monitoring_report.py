
from pathlib import Path
from datetime import datetime
from collections import Counter

from login_behavior_risk_scoring import (
    calculate_login_behavior_risk
)

REPORT_FILE = Path("reports/login_monitoring_report.txt")


def generate_login_monitoring_report():

    print("\n======================================")
    print(" SENTINELAI - LOGIN MONITORING REPORT")
    print("======================================")

    records = calculate_login_behavior_risk()

    if not records:
        print("No login records available!")
        return

    total_ips = len(records)

    risk_counts = Counter(
        record["risk_level"] for record in records
    )

    total_logins = sum(
        record["total_logins"] for record in records
    )

    total_failed = sum(
        record["failed_logins"] for record in records
    )

    average_score = sum(
        record["risk_score"] for record in records
    ) / total_ips

    REPORT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(REPORT_FILE, "w", encoding="utf-8") as file:

        file.write("SENTINELAI - LOGIN MONITORING REPORT\n")
        file.write("=" * 50 + "\n")
        file.write(f"Generated: {datetime.now()}\n\n")

        file.write("GENERAL STATISTICS\n")
        file.write("-" * 30 + "\n")
        file.write(f"Total IP Addresses: {total_ips}\n")
        file.write(f"Total Login Events: {total_logins}\n")
        file.write(f"Failed Login Events: {total_failed}\n")
        file.write(
            f"Average Risk Score: {average_score:.2f}\n\n"
        )

        file.write("RISK DISTRIBUTION\n")
        file.write("-" * 30 + "\n")

        for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
            file.write(
                f"{level}: {risk_counts.get(level, 0)}\n"
            )

        file.write("\nIP ADDRESS DETAILS\n")
        file.write("-" * 30 + "\n")

        for record in records:

            file.write(
                f"\nIP Address: {record['ip_address']}\n"
            )
            file.write(
                f"Total Logins: {record['total_logins']}\n"
            )
            file.write(
                f"Failed Logins: {record['failed_logins']}\n"
            )
            file.write(
                f"Unusual Time Events: {record['unusual_time_events']}\n"
            )
            file.write(
                f"Risk Score: {record['risk_score']}\n"
            )
            file.write(
                f"Risk Level: {record['risk_level']}\n"
            )

            file.write("-" * 30 + "\n")

    print("\nLogin monitoring report generated successfully!")
    print("Report saved at:", REPORT_FILE)


if __name__ == "__main__":
    generate_login_monitoring_report()
