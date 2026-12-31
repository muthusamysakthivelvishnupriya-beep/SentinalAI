
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "ip_reputation_results.json"

def calculate_reputation():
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

    ip_data = {}

    for incident in incidents:
        if not isinstance(incident, dict):
            continue

        ip = incident.get("ip_address") or incident.get("ip")
        if not ip:
            continue

        if ip not in ip_data:
            ip_data[ip] = {
                "event_count": 0,
                "risk_points": 0
            }

        ip_data[ip]["event_count"] += 1

        severity = str(incident.get("severity", "LOW")).upper()

        points = {
            "LOW": 5,
            "MEDIUM": 15,
            "HIGH": 25,
            "CRITICAL": 35
        }.get(severity, 0)

        ip_data[ip]["risk_points"] += points

    results = []

    for ip, details in ip_data.items():
        score = min(details["risk_points"], 100)

        if score >= 90:
            reputation = "CRITICAL RISK"
        elif score >= 70:
            reputation = "HIGH RISK"
        elif score >= 30:
            reputation = "MEDIUM RISK"
        else:
            reputation = "LOW RISK"

        results.append({
            "ip_address": ip,
            "event_count": details["event_count"],
            "reputation_score": score,
            "reputation_status": reputation
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("IP reputation scoring completed.")
    print("IPs analyzed:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    calculate_reputation()
