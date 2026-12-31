
import json
from pathlib import Path
from collections import defaultdict

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "repeated_login_results.json"

FAILED_LOGIN_THRESHOLD = 5


def detect_repeated_logins():
    if not INCIDENT_FILE.exists():
        print("Security incident file not found:", INCIDENT_FILE)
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

    failed_logins = defaultdict(int)

    for incident in incidents:
        if not isinstance(incident, dict):
            continue

        event_type = str(
            incident.get("event_type", incident.get("event", ""))
        ).lower()

        message = str(incident.get("message", "")).lower()

        is_failed_login = (
            "failed login" in event_type
            or "login failed" in event_type
            or "failed login" in message
            or "login failed" in message
        )

        if not is_failed_login:
            continue

        ip = incident.get("ip_address") or incident.get("ip")

        if ip:
            failed_logins[str(ip)] += 1

    results = []

    for ip, count in failed_logins.items():
        if count >= FAILED_LOGIN_THRESHOLD:
            results.append({
                "ip_address": ip,
                "failed_login_count": count,
                "status": "SUSPICIOUS"
            })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("Repeated login detection completed.")
    print("IPs checked:", len(failed_logins))
    print("Suspicious IPs:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    detect_repeated_logins()
