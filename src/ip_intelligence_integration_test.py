
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS = [
    "src/ip_reputation_scoring.py",
    "src/ip_geographic_analysis.py",
    "src/ip_risk_classifier.py",
    "src/threat_intelligence_correlation.py",
    "src/malicious_ip_pattern_analyzer.py",
    "reports/ip_intelligence_report.py"
]

passed = 0
failed = 0

print("=" * 55)
print("SENTINELAI - IP INTELLIGENCE INTEGRATION TEST")
print("=" * 55)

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
        print("PASSED: Execution successful.")
        passed += 1
    else:
        print("FAILED: Execution error.")
        print(result.stderr.strip())
        failed += 1

print("\n" + "=" * 55)
print("INTEGRATION TEST SUMMARY")
print("Passed:", passed)
print("Failed:", failed)
print("=" * 55)

if failed == 0:
    print("All integration scripts executed successfully.")
else:
    print("Some scripts require correction.")
