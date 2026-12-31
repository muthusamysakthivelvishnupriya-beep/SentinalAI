
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS = [
    "src/automated_threat_scoring.py",
    "src/suspicious_ip_detection.py",
    "src/repeated_login_detector.py",
    "src/threat_pattern_detector.py",
    "src/automated_threat_alert_generator.py"
]

print("=" * 55)
print("SENTINELAI - AUTOMATED THREAT INTEGRATION TEST")
print("=" * 55)

passed = 0
failed = 0

for script in SCRIPTS:
    script_path = PROJECT_ROOT / script

    print(f"\nRunning: {script}")

    if not script_path.exists():
        print("FAILED: Script not found.")
        failed += 1
        continue

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True
    )

    if result.stdout:
        print(result.stdout.strip())

    if result.returncode == 0:
        print("PASSED: Script executed without an error.")
        passed += 1
    else:
        print("FAILED: Script returned an error.")
        if result.stderr:
            print(result.stderr.strip())
        failed += 1

print("\n" + "=" * 55)
print("INTEGRATION TEST SUMMARY")
print("Passed:", passed)
print("Failed:", failed)
print("=" * 55)

if failed == 0:
    print("All scripts executed successfully.")
else:
    print("Some scripts need correction.")
