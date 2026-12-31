import json
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "suspicious_ip_results.json"

SUSPICIOUS_EVENT_THRESHOLD = 5


def load_incidents():
    if not INCIDENT_FILE.exists():
        print("Security incident file not found.")
        return []

    try:
        with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("incidents", [])

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error loading incidents: {error}")

    return []


def detect_suspicious_ips():
    incidents = load_incidents()

    ip_counts = Counter()

    for incident in incidents:
        if not isinstance(incident, dict):
            continue

        ip = incident.get(
            "ip_address",
            incident.get("ip")
        )

        if ip:
            ip_counts[str(ip)] += 1

    suspicious_ips = []

    for ip, count in ip_counts.items():
        if count >= SUSPICIOUS_EVENT_THRESHOLD:
            suspicious_ips.append({
                "ip_address": ip,
                "event_count": count,
                "status": "SUSPICIOUS"
            })

    result = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "threshold": SUSPICIOUS_EVENT_THRESHOLD,
        "total_unique_ips": len(ip_counts),
        "suspicious_ip_count": len(suspicious_ips),
        "suspicious_ips": suspicious_ips
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("\n===== SUSPICIOUS IP DETECTION =====")
    print(f"Unique IP addresses: {len(ip_counts)}")
    print(f"Suspicious IP addresses: {len(suspicious_ips)}")

    for item in suspicious_ips:
        print(
            f"{item['ip_address']} - "
            f"{item['event_count']} events"
        )

    print(f"Results saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    detect_suspicious_ips()