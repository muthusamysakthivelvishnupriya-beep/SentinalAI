
import json
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "logs" /
    "final_ai_threat_scores.json"
)

HISTORY_FILE = (
    PROJECT_ROOT / "logs" /
    "ai_analysis_history.json"
)


def log_ai_analysis_history():

    print("\n======================================")
    print(" SENTINELAI - AI ANALYSIS HISTORY")
    print("======================================")

    if not INPUT_FILE.exists():
        print("Final AI threat scores not found!")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            print("Invalid threat score file format!")
            return

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read threat scores:", error)
        return

    history = []

    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            print("Previous history unavailable. Starting new history.")
            history = []

    snapshot = {
        "analysis_id": len(history) + 1,
        "timestamp": datetime.now().astimezone().isoformat(),
        "total_analyzed": len(records),
        "threat_records": records
    }

    history.append(snapshot)

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print("\nAI ANALYSIS HISTORY SAVED")
    print("-" * 40)
    print("Analysis ID:", snapshot["analysis_id"])
    print("Records analyzed:", snapshot["total_analyzed"])
    print("Timestamp:", snapshot["timestamp"])
    print("\nHistory entries:", len(history))
    print("Saved at:", HISTORY_FILE)


if __name__ == "__main__":
    log_ai_analysis_history()
