import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DIRECTORIES = [
    "config",
    "src",
    "dashboard",
    "reports",
    "logs",
    "data"
]

def check_system_health():
    results = {}

    for folder in REQUIRED_DIRECTORIES:
        path = PROJECT_ROOT / folder
        results[folder] = "HEALTHY" if path.is_dir() else "MISSING"

    return results

def main():
    print("=" * 55)
    print("SENTINELAI SYSTEM HEALTH MONITOR")
    print("=" * 55)

    health = check_system_health()

    for folder, status in health.items():
        print(f"{folder}: {status}")

    healthy_count = sum(
        1 for status in health.values()
        if status == "HEALTHY"
    )

    overall = (
        "HEALTHY"
        if healthy_count == len(REQUIRED_DIRECTORIES)
        else "WARNING"
    )

    report = {
        "timestamp": datetime.now().isoformat(),
        "overall_status": overall,
        "healthy_directories": healthy_count,
        "total_directories": len(REQUIRED_DIRECTORIES),
        "directory_status": health
    }

    output_file = PROJECT_ROOT / "reports" / "system_health_report.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("-" * 55)
    print("Overall system status:", overall)
    print("Health report saved:", output_file)
    print("=" * 55)

if __name__ == "__main__":
    main()