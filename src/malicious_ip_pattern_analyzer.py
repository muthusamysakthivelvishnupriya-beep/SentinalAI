
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "malicious_ip_patterns.json"

def analyze_patterns():
    if not INCIDENT_FILE.exists():
        print("Incident file not found:", INCIDENT_FILE)
        return

    try:
        with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
            incidents = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read incident file:", error)
        return

    if isinstance(incidents, dict):
        incidents = incidents.get("incidents", [])

    if not isinstance(incidents, list):
        print("Invalid incident data format.")
        return

    ip_events = Counter()
    severity_patterns = Counter()

    for incident in incidents:
        if not isinstance(incident, dict):
            continue

        ip = incident.get("ip_address") or incident.get("ip")

        if not ip:
            continue

        ip_events[str(ip)] += 1

        severity = str(
            incident.get("severity", "UNKNOWN")
        ).upper()

        severity_patterns[severity] += 1

    patterns = []

    for ip, count in ip_events.items():
        if count >= 5:
            patterns.append({
                "ip_address": ip,
                "event_count": count,
                "pattern": "Repeated IP activity",
                "classification": "SUSPICIOUS"
            })

    results = {
        "total_unique_ips": len(ip_events),
        "suspicious_patterns": patterns,
        "severity_distribution": dict(severity_patterns)
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("IP pattern analysis completed.")
    print("Unique IPs:", len(ip_events))
    print("Suspicious patterns:", len(patterns))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    analyze_patterns()
