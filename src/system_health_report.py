
import psutil
import json
from pathlib import Path
from datetime import datetime

REPORT_FILE = Path("reports/system_health.json")


def generate_health_report():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    report = {
        "timestamp": datetime.now().isoformat(),
        "cpu_usage": cpu,
        "memory_usage": memory.percent,
        "disk_usage": disk.percent,
        "status": "NORMAL"
    }

    if cpu >= 80 or memory.percent >= 80 or disk.percent >= 90:
        report["status"] = "WARNING"

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("=" * 50)
    print("       SENTINELAI SYSTEM HEALTH REPORT")
    print("=" * 50)

    print("CPU Usage:", cpu, "%")
    print("Memory Usage:", memory.percent, "%")
    print("Disk Usage:", disk.percent, "%")
    print("System Status:", report["status"])

    print("-" * 50)
    print("Report saved:", REPORT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    generate_health_report()
