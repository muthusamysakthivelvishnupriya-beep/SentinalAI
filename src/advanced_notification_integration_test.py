import json
import sys
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS = [
    "src/critical_threat_notification.py",
    "src/high_risk_notification.py",
    "src/notification_history_manager.py",
    "src/alert_priority_manager.py",
    "reports/advanced_notification_report.py"
]

print("=" * 55)
print("SENTINELAI NOTIFICATION INTEGRATION TEST")
print("=" * 55)

failed = []

for script in SCRIPTS:
    script_path = PROJECT_ROOT / script
    print(f"\nRunning: {script}")

    if not script_path.exists():
        print("FAILED: Script not found")
        failed.append(script)
        continue

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("PASSED: Script executed without errors")
    else:
        print("FAILED")
        print(result.stderr)
        failed.append(script)

print("\n" + "=" * 55)

if failed:
    print("TEST RESULT: FAILED")
    print("Failed scripts:")
    for script in failed:
        print("-", script)
else:
    print("TEST RESULT: ALL SCRIPTS EXECUTED SUCCESSFULLY")

print("=" * 55)