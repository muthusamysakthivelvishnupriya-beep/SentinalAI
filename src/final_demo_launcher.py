import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DEMO_OPTIONS = {
    "1": {
        "name": "Main Security Dashboard",
        "file": "dashboard/app.py"
    },
    "2": {
        "name": "Attack Scenario Dashboard",
        "file": "dashboard/attack_scenario_dashboard.py"
    },
    "3": {
        "name": "IP Intelligence Dashboard",
        "file": "dashboard/ip_intelligence_dashboard.py"
    },
    "4": {
        "name": "Security Statistics Dashboard",
        "file": "dashboard/security_statistics_dashboard.py"
    },
    "5": {
        "name": "Advanced Notification Dashboard",
        "file": "dashboard/advanced_notification_dashboard.py"
    }
}


def show_menu():
    print("\n================================")
    print("       SENTINELAI DEMO")
    print("================================")

    for key, option in DEMO_OPTIONS.items():
        print(f"{key}. {option['name']}")

    print("0. Exit")
    print("================================")


def launch_dashboard(option):
    script_path = PROJECT_ROOT / option["file"]

    if not script_path.is_file():
        print(f"\nERROR: File not found: {option['file']}")
        return

    print(f"\nLaunching {option['name']}...")

    try:
        subprocess.run(
            [
                sys.executable,
                "-m",
                "streamlit",
                "run",
                str(script_path)
            ],
            cwd=PROJECT_ROOT,
            check=False
        )

    except Exception as error:
        print(f"Launch error: {error}")


def main():
    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Exiting SentinelAI Demo.")
            break

        if choice in DEMO_OPTIONS:
            launch_dashboard(DEMO_OPTIONS[choice])
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()