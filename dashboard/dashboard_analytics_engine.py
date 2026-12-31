import sys
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIRECTORY = PROJECT_ROOT / "dashboard"

sys.path.insert(0, str(DASHBOARD_DIRECTORY))

from ai_dashboard_connector import get_ai_dashboard_data
from threat_intelligence_connector import get_threat_intelligence_data
from incident_dashboard_connector import get_incident_dashboard_data
from notification_dashboard_connector import get_notification_dashboard_data

OUTPUT_FILE = PROJECT_ROOT / "logs" / "dashboard_analytics.json"


def generate_dashboard_analytics():

    ai_data = get_ai_dashboard_data()
    intelligence_data = get_threat_intelligence_data()
    incident_data = get_incident_dashboard_data()
    notification_data = get_notification_dashboard_data()

    analytics = {
        "generated_at": datetime.now().isoformat(),

        "ai_analytics": {
            "total_records": ai_data["total_ai_records"],
            "average_risk_score": ai_data["average_risk_score"],
            "risk_distribution": ai_data["risk_distribution"]
        },

        "threat_intelligence_analytics": {
            "total_records": intelligence_data["total_enriched_records"],
            "database_matches": intelligence_data["matched_records"],
            "unmatched_records": intelligence_data["unmatched_records"],
            "risk_distribution": intelligence_data["threat_distribution"]
        },

        "incident_analytics": {
            "total_incidents": incident_data["total_incidents"],
            "open_incidents": incident_data["open_incidents"],
            "risk_distribution": incident_data["risk_distribution"],
            "status_distribution": incident_data["status_distribution"]
        },

        "notification_analytics": {
            "total_notifications": notification_data["total_notifications"],
            "priority_records": notification_data["priority_records"],
            "status_records": notification_data["status_records"],
            "risk_distribution": notification_data["risk_distribution"]
        }
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(analytics, file, indent=4)

    return analytics


def display_dashboard_analytics():

    data = generate_dashboard_analytics()

    print("\n============================================")
    print(" SENTINELAI - CENTRAL DASHBOARD ANALYTICS")
    print("============================================")

    print("\nAI ANALYTICS")
    print("Total AI Records:",
          data["ai_analytics"]["total_records"])
    print("Average Risk Score:",
          data["ai_analytics"]["average_risk_score"])

    print("\nTHREAT INTELLIGENCE")
    print("Total Records:",
          data["threat_intelligence_analytics"]["total_records"])
    print("Database Matches:",
          data["threat_intelligence_analytics"]["database_matches"])

    print("\nSECURITY INCIDENTS")
    print("Total Incidents:",
          data["incident_analytics"]["total_incidents"])
    print("Open Incidents:",
          data["incident_analytics"]["open_incidents"])

    print("\nNOTIFICATIONS")
    print("Total Notifications:",
          data["notification_analytics"]["total_notifications"])

    print("\nAnalytics saved to:")
    print(OUTPUT_FILE)

    print("\nCentral dashboard analytics generated successfully!")


if __name__ == "__main__":
    display_dashboard_analytics()