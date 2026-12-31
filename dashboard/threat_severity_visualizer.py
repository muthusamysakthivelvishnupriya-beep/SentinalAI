
import json
from pathlib import Path
from collections import Counter
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCORE_FILE = PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
REPORT_DIR = PROJECT_ROOT / "reports"


def visualize_threat_severity():
    if not SCORE_FILE.exists():
        print("Threat score file not found.")
        return

    with open(SCORE_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        print("Invalid threat score data format.")
        return

    severity_counts = Counter()

    for record in records:
        if isinstance(record, dict):
            severity = str(
                record.get("final_risk_level", record.get("severity", "UNKNOWN"))
            ).upper()
            severity_counts[severity] += 1

    if not severity_counts:
        print("No severity data available.")
        return

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(10, 6))
    plt.style.use("dark_background")

    plt.bar(
        severity_counts.keys(),
        severity_counts.values()
    )

    plt.title("SentinelAI - Threat Severity Distribution")
    plt.xlabel("Threat Severity")
    plt.ylabel("Number of Events")
    plt.tight_layout()

    output_file = REPORT_DIR / "threat_severity_chart.png"
    plt.savefig(output_file, dpi=120)
    plt.close()

    print("Threat severity chart saved to:", output_file)


if __name__ == "__main__":
    visualize_threat_severity()
