import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIRECTORY = PROJECT_ROOT / "dashboard"

sys.path.insert(0, str(DASHBOARD_DIRECTORY))

from ai_dashboard_connector import get_ai_dashboard_data


def filter_dashboard_records(
    records,
    search_text="",
    risk_level="ALL"
):

    filtered_records = []

    search_text = search_text.strip().lower()
    risk_level = risk_level.upper()

    for record in records:

        ip_address = str(
            record.get("ip_address", "")
        ).lower()

        record_risk = str(
            record.get("final_risk_level", "UNKNOWN")
        ).upper()

        if search_text and search_text not in ip_address:
            continue

        if risk_level != "ALL" and record_risk != risk_level:
            continue

        filtered_records.append(record)

    return filtered_records


def display_filtered_records():

    data = get_ai_dashboard_data()

    records = data["ai_records"]

    print("\n========================================")
    print(" SENTINELAI - DASHBOARD FILTER ENGINE")
    print("========================================")

    print("Total Records:", len(records))

    search_text = input(
        "\nEnter IP address to search (or press Enter for all): "
    )

    print("\nRisk Levels:")
    print("1. ALL")
    print("2. CRITICAL")
    print("3. HIGH")
    print("4. MEDIUM")
    print("5. LOW")

    choice = input("\nSelect risk level: ").strip()

    risk_options = {
        "1": "ALL",
        "2": "CRITICAL",
        "3": "HIGH",
        "4": "MEDIUM",
        "5": "LOW"
    }

    selected_risk = risk_options.get(choice, "ALL")

    results = filter_dashboard_records(
        records,
        search_text,
        selected_risk
    )

    print("\nFILTER RESULTS")
    print("Matching Records:", len(results))

    for record in results:

        print("\nIP Address:", record.get("ip_address"))
        print("Risk Level:", record.get("final_risk_level"))
        print("Threat Score:", record.get("final_threat_score"))

    if not results:
        print("\nNo matching records found.")

    print("\nDashboard filtering completed!")


if __name__ == "__main__":
    display_filtered_records()