
import json
from pathlib import Path

HISTORY_FILE = Path("data/threat_history.json")


def view_threat_history():

    print("\n====================================")
    print(" SENTINELAI - THREAT HISTORY VIEWER")
    print("====================================")

    if not HISTORY_FILE.exists():
        print("Threat history not found!")
        return

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("History loading error:", error)
        return

    if not isinstance(history, list):
        print("Invalid history format!")
        return

    search_ip = input("\nEnter IP address: ").strip()

    matching_records = [
        record for record in history
        if isinstance(record, dict)
        and record.get("ip_address") == search_ip
    ]

    print("\nTHREAT HISTORY")
    print("-" * 40)

    if not matching_records:
        print("No history found for this IP address.")
        return

    for index, record in enumerate(matching_records, start=1):

        print(f"\nRecord {index}")
        print("IP Address:", record.get("ip_address", "Unknown"))
        print("Threat Level:", record.get("threat_level", "Unknown"))
        print("Classification:", record.get("classification", "Unknown"))
        print("Recorded At:", record.get("recorded_at", "Unknown"))
        print("-" * 40)

    print("Total history records:", len(matching_records))


if __name__ == "__main__":
    view_threat_history()
