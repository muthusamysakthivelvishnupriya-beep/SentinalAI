import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INCIDENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "automated_threat_scores.json"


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


def calculate_risk_score(incident):
    score = 0

    severity = str(incident.get("severity", "")).upper()

    severity_scores = {
        "LOW": 10,
        "MEDIUM": 30,
        "HIGH": 60,
        "CRITICAL": 80
    }

    score += severity_scores.get(severity, 0)

    failed_attempts = incident.get("failed_attempts", 0)

    try:
        failed_attempts = max(0, int(failed_attempts))
    except (TypeError, ValueError):
        failed_attempts = 0

    score += min(failed_attempts * 5, 20)

    return min(score, 100)


def run_scoring_engine():
    incidents = load_incidents()
    results = []

    for index, incident in enumerate(incidents):
        if not isinstance(incident, dict):
            continue

        score = calculate_risk_score(incident)

        if score >= 90:
            risk_level = "CRITICAL"
        elif score >= 70:
            risk_level = "HIGH"
        elif score >= 30:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        results.append({
            "event_id": index + 1,
            "ip_address": incident.get(
                "ip_address",
                incident.get("ip", "Unknown")
            ),
            "original_severity": incident.get("severity", "UNKNOWN"),
            "automated_threat_score": score,
            "automated_risk_level": risk_level,
            "analyzed_at": datetime.now(timezone.utc).isoformat()
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\n===== AUTOMATED THREAT SCORING =====")
    print(f"Incidents analyzed: {len(results)}")
    print(f"Results saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    run_scoring_engine()