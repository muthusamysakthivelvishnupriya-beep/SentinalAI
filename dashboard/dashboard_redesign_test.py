from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "config/dashboard_redesign_config.py",
    "dashboard/dashboard_theme_manager.py",
    "dashboard/dashboard_metrics_cards.py",
    "dashboard/dashboard_navigation.py",
    "dashboard/security_overview_page.py",
    "dashboard/threat_analytics_page.py",
    "dashboard/ip_security_analytics_page.py",
    "dashboard/security_reports_page.py"
]


def run_test():
    print("\n===== SENTINELAI DASHBOARD REDESIGN TEST =====")

    passed = 0
    failed = 0

    for relative_path in REQUIRED_FILES:
        file_path = PROJECT_ROOT / relative_path

        if file_path.exists():
            print(f"PASS: {relative_path}")
            passed += 1
        else:
            print(f"FAIL: {relative_path}")
            failed += 1

    print("\n===== TEST SUMMARY =====")
    print(f"Files found: {passed}")
    print(f"Files missing: {failed}")

    if failed == 0:
        print("Dashboard redesign structure test completed.")
    else:
        print("Some dashboard files are missing.")


if __name__ == "__main__":
    run_test()