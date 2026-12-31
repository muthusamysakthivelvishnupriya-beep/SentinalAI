
import json
from pathlib import Path
from datetime import datetime

FILES = {
    "system_health": Path("reports/system_health.json"),
    "process_risks": Path("reports/process_risk_report.json"),
    "network_events": Path("logs/network_events.json")
}

OUTPUT_FILE = Path("reports/monitoring_summary.json")


def load_json(path, default):
    if not path.exists():
        return default

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def generate_summary():

    system = load_json(FILES["system_health"], {})
    processes = load_json(FILES["process_risks"], {})
    network = load_json(FILES["network_events"], [])

    summary = {
        "generated_at": datetime.now().isoformat(),
        "system_health": system,
        "high_resource_processes": processes.get(
            "total_high_resource_processes", 0
        ),
        "recorded_network_events": len(network),
        "report_status": "COMPLETED"
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("=" * 50)
    print("    SENTINELAI MONITORING SUMMARY")
    print("=" * 50)

    print("System Health:", system.get("status", "NOT AVAILABLE"))
    print("High Resource Processes:",
          summary["high_resource_processes"])
    print("Network Events:", summary["recorded_network_events"])

    print("-" * 50)
    print("Summary generated successfully!")
    print("Saved to:", OUTPUT_FILE)
    print("=" * 50)


if __name__ == "__main__":
    generate_summary()
