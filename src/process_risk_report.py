
import psutil
import json
from pathlib import Path
from datetime import datetime

REPORT_FILE = Path("reports/process_risk_report.json")


def generate_process_report():

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            info = process.info
            memory = info["memory_percent"] or 0

            if memory >= 5:
                processes.append({
                    "pid": info["pid"],
                    "name": info["name"] or "Unknown",
                    "memory_usage": round(memory, 2),
                    "risk_status": "HIGH RESOURCE USAGE"
                })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_high_resource_processes": len(processes),
        "processes": processes
    }

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("=" * 50)
    print("    SENTINELAI PROCESS RISK REPORT")
    print("=" * 50)

    print("Processes identified:", len(processes))

    for process in processes:
        print(
            process["name"],
            "| Memory:",
            process["memory_usage"],
            "%"
        )

    print("-" * 50)
    print("Report saved:", REPORT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    generate_process_report()
