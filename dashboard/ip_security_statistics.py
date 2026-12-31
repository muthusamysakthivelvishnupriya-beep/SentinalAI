
import json
from pathlib import Path
from collections import defaultdict

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def calculate_ip_statistics():
    if not EVENT_FILE.exists():
        print("Security incident file not found.")
        return {}

    with open(EVENT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        events = data.get("incidents", [])
    elif isinstance(data, list):
        events = data
    else:
        events = []

    if not isinstance(events, list):
        events = []

    ip_data = defaultdict(lambda: {
        "event_count": 0,
        "risk_levels": {}
    })

    for event in events:
        if not isinstance(event, dict):
            continue

        ip = event.get("ip_address") or event.get("ip")

        if not ip:
            continue

        ip = str(ip)
        risk = str(event.get("risk_level", "UNKNOWN")).upper()

        ip_data[ip]["event_count"] += 1

        risk_counts = ip_data[ip]["risk_levels"]
        risk_counts[risk] = risk_counts.get(risk, 0) + 1

    results = dict(ip_data)

    print("\n===== IP SECURITY STATISTICS =====")
    print("Unique IP Addresses:", len(results))

    for ip, details in results.items():
        print(f"\nIP Address: {ip}")
        print("Event Count:", details["event_count"])
        print("Risk Distribution:", details["risk_levels"])

    return results


if __name__ == "__main__":
    calculate_ip_statistics()
