import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_FILE = PROJECT_ROOT / "logs" / "security_incidents.json"


def monitor_log_changes():
    print("===== SENTINELAI LIVE LOG CHANGE DETECTOR =====")
    print("Monitoring security incident file...")
    print("Press Ctrl + C to stop.\n")

    last_modified = None

    try:
        while True:
            if LOG_FILE.exists():
                current_modified = LOG_FILE.stat().st_mtime

                if last_modified is None:
                    last_modified = current_modified
                    print("Monitoring started successfully.")

                elif current_modified != last_modified:
                    print("ALERT: Security log file changed!")
                    print("Updated:", time.ctime(current_modified))
                    last_modified = current_modified

            else:
                print("Waiting for security log file...")

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nLive log monitoring stopped.")


if __name__ == "__main__":
    monitor_log_changes()