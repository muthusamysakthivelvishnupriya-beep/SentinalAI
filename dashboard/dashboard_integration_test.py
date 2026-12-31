import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIRECTORY = PROJECT_ROOT / "dashboard"

sys.path.insert(0, str(DASHBOARD_DIRECTORY))

from ai_dashboard_connector import get_ai_dashboard_data
from threat_intelligence_connector import get_threat_intelligence_data
from incident_dashboard_connector import get_incident_dashboard_data
from notification_dashboard_connector import get_notification_dashboard_data
from dashboard_analytics_engine import generate_dashboard_analytics


def run_dashboard_tests():

    print("\n==========================================")
    print(" SENTINELAI - DASHBOARD INTEGRATION TEST")
    print("==========================================")

    tests = []

    # Test 1: AI connector
    try:
        ai = get_ai_dashboard_data()
        tests.append(("AI Dashboard Connector", isinstance(ai, dict)))
    except Exception as error:
        print("AI Connector Error:", error)
        tests.append(("AI Dashboard Connector", False))

    # Test 2: Threat intelligence connector
    try:
        intelligence = get_threat_intelligence_data()
        tests.append((
            "Threat Intelligence Connector",
            isinstance(intelligence, dict)
        ))
    except Exception as error:
        print("Threat Intelligence Error:", error)
        tests.append(("Threat Intelligence Connector", False))

    # Test 3: Incident connector
    try:
        incidents = get_incident_dashboard_data()
        tests.append((
            "Incident Dashboard Connector",
            isinstance(incidents, dict)
        ))
    except Exception as error:
        print("Incident Connector Error:", error)
        tests.append(("Incident Dashboard Connector", False))

    # Test 4: Notification connector
    try:
        notifications = get_notification_dashboard_data()
        tests.append((
            "Notification Dashboard Connector",
            isinstance(notifications, dict)
        ))
    except Exception as error:
        print("Notification Connector Error:", error)
        tests.append(("Notification Dashboard Connector", False))

    # Test 5: Central analytics engine
    try:
        analytics = generate_dashboard_analytics()
        tests.append((
            "Central Analytics Engine",
            isinstance(analytics, dict)
        ))
    except Exception as error:
        print("Analytics Engine Error:", error)
        tests.append(("Central Analytics Engine", False))

    print("\nTEST RESULTS")

    passed = 0

    for name, success in tests:

        status = "PASS" if success else "FAIL"

        print(f"{name}: {status}")

        if success:
            passed += 1

    failed = len(tests) - passed

    print("\n==========================================")
    print("TOTAL TESTS:", len(tests))
    print("PASSED:", passed)
    print("FAILED:", failed)

    if failed == 0:
        print("RESULT: ALL TESTS PASSED")
    else:
        print("RESULT: SOME TESTS NEED REVIEW")

    print("==========================================")


if __name__ == "__main__":
    run_dashboard_tests()