
from collections import Counter
from pathlib import Path
import matplotlib.pyplot as plt

from ip_threat_scoring_engine import calculate_threat_score

OUTPUT_FILE = Path("reports/ip_risk_distribution.png")


def visualize_ip_risk():

    print("\n====================================")
    print(" SENTINELAI - IP RISK VISUALIZER")
    print("====================================")

    records = calculate_threat_score()

    if not records:
        print("No risk records available!")
        return

    risk_counts = Counter(
        record["risk_category"] for record in records
    )

    labels = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]

    values = [
        risk_counts.get(level, 0)
        for level in labels
    ]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 6))

    plt.bar(labels, values)

    plt.title("SentinelAI - IP Risk Distribution")
    plt.xlabel("Risk Category")
    plt.ylabel("Number of IP Addresses")

    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig(OUTPUT_FILE, dpi=150)
    plt.close()

    print("\nRisk visualization generated successfully!")
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    visualize_ip_risk()
