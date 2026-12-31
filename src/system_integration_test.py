import json
import sys
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS = [
    "src/system_module_scanner.py",
    "src/project_structure_validator.py",
    "src/system_file_manager.py",
    "src/system_health_monitor.py",
    "src/integrated_security_data_collector.py",
    "src/unified_security_summary.py"
]

OUTPUT_FILES = [
    "reports/system_file_summary.json",
    "reports/system_health_report.json",
    "logs/integrated_security_data.json",
    "reports/unified_security_summary.json"
]

print("=" * 55)
print("SENTINELAI SYSTEM INTEGRATION TEST")
print("=" * 55)

failed = []

for script in SCRIPTS:
    path = PROJECT_ROOT / script
    print(f"\nRunning: {script}")

    if not path.exists():
        print("[FAILED] Script not found")
        failed.append(script)
        continue

    result = subprocess.run(
        [sys.executable, str(path)],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("[PASSED] Script executed")
    else:
        print("[FAILED] Script error")
        print(result.stderr)
        failed.append(script)

print("\nChecking generated output files:")

for filename in OUTPUT_FILES:
    path = PROJECT_ROOT / filename

    if path.exists() and path.stat().st_size > 0:
        print(f"[FOUND] {filename}")
    else:
        print(f"[MISSING] {filename}")
        failed.append(filename)

print("\n" + "=" * 55)

if failed:
    print("INTEGRATION TEST: FAILED")
    for item in failed:
        print("-", item)
else:
    print("INTEGRATION TEST: ALL CHECKS PASSED")

print("=" * 55)