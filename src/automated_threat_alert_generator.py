
import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCORE_FILE = PROJECT_ROOT / "logs" / "automated_threat_scores.json"
OUTPUT_FILE = PROJECT_ROOT / "logs" / "automated_threat_alerts.json"

HIGH_THRESHOLD = 70
CRITICAL_THRESHOLD = 90


def generate_alerts():
    if not SCORE_FILE.exists():
        print("Threat score file not found:", SCORE_FILE)
        return

    try:
        with open(SCORE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read threat score file:", error)
        return

    if isinstance(data, dict):
        scores = data.get("scores", data.get("results", []))
    else:
        scores = data

    if not isinstance(scores, list):
        print("Invalid threat score data format.")
        return

    alerts = []

    for item in scores:
        if not isinstance(item, dict):
            continue

        try:
            score = float(item.get("threat_score", item.get("score", 0)))
        except (TypeError, ValueError):
            continue

        if score < HIGH_THRESHOLD:
            continue

        severity = "CRITICAL" if score >= CRITICAL_THRESHOLD else "HIGH"

        alerts.append({
            "ip_address": item.get("ip_address", item.get("ip", "Unknown")),
            "threat_score": score,
            "severity": severity,
            "message": f"{severity} threat detected",
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(alerts, file, indent=4)

    print("Automated threat alert generation completed.")
    print("Alerts generated:", len(alerts))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_alerts()
