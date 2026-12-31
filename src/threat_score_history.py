
import json
from pathlib import Path
from datetime import datetime

from ip_threat_scoring_engine import calculate_threat_score

HISTORY_FILE = Path("data/threat_score_history.json")


def save_threat_score_history():

    print("\n====================================")
    print(" SENTINELAI - THREAT SCORE HISTORY")
    print("====================================")

    results = calculate_threat_score()

    if not results:
        print("No threat scores available!")
        return

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    history = []

    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except json.JSONDecodeError:
            print("Existing history is invalid. Starting a new history.")
            history = []

        except OSError as error:
            print("Unable to read history:", error)
            return

    snapshot = {
        "recorded_at": datetime.now().isoformat(),
        "total_records": len(results),
        "threat_scores": results
    }

    history.append(snapshot)

    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)

        print("\nThreat score history saved successfully!")
        print("Records saved:", len(results))
        print("History file:", HISTORY_FILE)

    except OSError as error:
        print("Unable to save history:", error)


if __name__ == "__main__":
    save_threat_score_history()
