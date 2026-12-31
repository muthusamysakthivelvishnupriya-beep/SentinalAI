
import json
from pathlib import Path
from collections import Counter
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"
REPORT_DIR = PROJECT_ROOT / "reports"


def create_event_timeline():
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

    timestamps = []

    for event in events:
        if isinstance(event, dict):
            timestamp = event.get("timestamp")
            if timestamp:
                timestamps.append(str(timestamp))

    if not timestamps:
        print("No timestamp data available.")
        return

    counts = Counter(timestamps)
    ordered = sorted(counts.items())

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    plt.style.use("dark_background")
    plt.figure(figsize=(12, 6))

    plt.plot(
        [item[0] for item in ordered],
        [item[1] for item in ordered],
        marker="o"
    )

    plt.title("SentinelAI - Security Event Timeline")
    plt.xlabel("Event Timestamp")
    plt.ylabel("Number of Events")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    output = REPORT_DIR / "security_event_timeline.png"
    plt.savefig(output, dpi=120)
    plt.close()

    print("Timeline chart saved:", output)


if __name__ == "__main__":
    create_event_timeline()
