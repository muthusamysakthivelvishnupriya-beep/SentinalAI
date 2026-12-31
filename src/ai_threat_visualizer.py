
import json
from pathlib import Path
from collections import Counter

import matplotlib.pyplot as plt

LOG_FILE = Path("logs/ai_threat_history.json")
OUTPUT_DIR = Path("reports")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def create_ai_visualization():

    if not LOG_FILE.exists():
        print("AI threat history not found!")
        return

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Unable to read AI threat history!")
        return

    if not isinstance(history, list) or not history:
        print("No valid AI threat records available!")
        return

    prediction_counts = Counter(
        record.get("prediction", "UNKNOWN")
        for record in history
    )

    severity_counts = Counter(
        record.get("severity", "UNKNOWN")
        for record in history
    )

    probabilities = [
        float(record.get("attack_probability", 0))
        for record in history
    ]

    average_probability = sum(probabilities) / len(probabilities)

    figure, axes = plt.subplots(1, 3, figsize=(17, 5))

    axes[0].bar(
        ["Attack", "Normal"],
        [
            prediction_counts.get("SIMULATED ATTACK PATTERN", 0),
            prediction_counts.get("NORMAL LOGIN PATTERN", 0)
        ]
    )
    axes[0].set_title("AI Prediction Analysis")
    axes[0].set_ylabel("Number of Predictions")

    axes[1].pie(
        list(severity_counts.values()),
        labels=list(severity_counts.keys()),
        autopct="%1.1f%%",
        startangle=90
    )
    axes[1].set_title("Threat Severity Distribution")

    axes[2].bar(
        ["Average Attack Probability"],
        [average_probability]
    )
    axes[2].set_ylim(0, 100)
    axes[2].set_ylabel("Probability (%)")
    axes[2].set_title("Average Attack Probability")

    figure.suptitle("SENTINELAI - AI THREAT ANALYTICS")
    figure.tight_layout()

    output_file = OUTPUT_DIR / "ai_threat_analytics.png"

    figure.savefig(output_file, dpi=150, bbox_inches="tight")
    plt.close(figure)

    print("\nAI threat visualization created successfully!")
    print(f"Saved at: {output_file}")


if __name__ == "__main__":
    create_ai_visualization()
