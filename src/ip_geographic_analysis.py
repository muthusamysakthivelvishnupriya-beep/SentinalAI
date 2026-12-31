
import json
import ipaddress
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "ip_geographic_results.json"


def classify_ip(ip):
    try:
        address = ipaddress.ip_address(ip)

        if address.is_loopback:
            return "Loopback"
        if address.is_private:
            return "Private Network"
        if address.is_reserved:
            return "Reserved Address"
        if address.is_global:
            return "Public IP"
        return "Special Purpose"

    except ValueError:
        return "Invalid IP"


def analyze_geographic_ips():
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

    ip_counts = Counter()

    for incident in incidents:
        if not isinstance(incident, dict):
            continue

        ip = incident.get("ip_address") or incident.get("ip")

        if ip:
            ip_counts[str(ip)] += 1

    results = []

    for ip, count in ip_counts.items():
        results.append({
            "ip_address": ip,
            "event_count": count,
            "network_category": classify_ip(ip),
            "geographic_location": "Unknown - No geolocation database connected"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("IP network classification completed.")
    print("Unique IPs analyzed:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    analyze_geographic_ips()
