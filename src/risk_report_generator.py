
import json
from pathlib import Path
from collections import Counter
from datetime import datetime

LOG_FILE = Path("data/sample_logs.json")
REPORT_FILE = Path("reports/ip_risk_report.json")


def classify_risk(attempts):

    if attempts >= 10:
        return "CRITICAL"
    elif attempts >= 5:
        return "HIGH"
    elif attempts >= 3:
        return "MEDIUM"
    elif attempts >= 1:
        return "LOW"
    return "SAFE"


def generate_risk_report():

    if not LOG_FILE.exists():
        print("Security log file not found!")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    failed = Counter()
    successful = Counter()

    for event in logs:

        ip = event.get("ip_address", "Unknown")
        status = event.get("status", "").upper()

        if status == "FAILED":
            failed[ip] += 1

        elif status == "SUCCESS":
            successful[ip] += 1

    all_ips = set(failed) | set(successful)

    report = []

    for ip in sorted(all_ips):

        attempts = failed[ip]

        report.append({
            "ip_address": ip,
            "successful_logins": successful[ip],
            "failed_attempts": attempts,
            "risk_level": classify_risk(attempts)
        })

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    output = {
        "generated_at": datetime.now().isoformat(),
        "total_ips": len(report),
        "ip_analysis": report
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("=" * 45)
    print("SENTINELAI IP RISK REPORT")
    print("=" * 45)
    print("Total IP Addresses:", len(report))
    print("Report saved:", REPORT_FILE)
    print("Generation successful!")
    print("=" * 45)


if __name__ == "__main__":
    generate_risk_report()
