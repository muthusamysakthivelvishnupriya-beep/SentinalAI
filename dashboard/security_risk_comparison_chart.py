
import json
from pathlib import Path
from collections import Counter
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
REPORT_DIR = PROJECT_ROOT / "reports"


def create_risk_comparison():
    if not EVENT_FILE.exists():
        print("Security incident file not found.")
        return

    with open(EVENT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        events = data.get("incidents", [])
    elif isinstance(data, list):
        events = data
    else:
        events = []

    risk_counts = Counter()

    for event in events:
        if isinstance(event, dict):
            risk = str(event.get("risk_level", "UNKNOWN")).upper()
            risk_counts[risk] += 1

    if not risk_counts:
        print("No risk comparison data available.")
        return

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    plt.style.use("dark_background")
    plt.figure(figsize=(10, 6))

    plt.barh(
        list(risk_counts.keys()),
        list(risk_counts.values())
    )

    plt.title("SentinelAI - Security Risk Comparison")
    plt.xlabel("Number of Security Events")
    plt.ylabel("Risk Level")
    plt.tight_layout()

    output = REPORT_DIR / "security_risk_comparison.png"
    plt.savefig(output, dpi=120)
    plt.close()

    print("Risk comparison chart saved:", output)


if __name__ == "__main__":
    create_risk_comparison()
