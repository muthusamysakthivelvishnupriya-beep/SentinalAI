import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "config/system_integration_config.py",
    "src/system_module_scanner.py",
    "src/project_structure_validator.py",
    "src/system_file_manager.py",
    "src/system_health_monitor.py",
    "src/integrated_security_data_collector.py",
    "src/unified_security_summary.py",
    "src/system_integration_test.py",
    "dashboard/system_integration_dashboard.py",
    "reports/system_file_summary.json",
    "reports/system_health_report.json",
    "reports/unified_security_summary.json",
    "logs/integrated_security_data.json"
]

print("=" * 60)
print("SENTINELAI - DAY 26 FINAL VALIDATION")
print("=" * 60)

passed = 0
failed = 0

for filename in REQUIRED_FILES:
    path = PROJECT_ROOT / filename

    if path.is_file() and path.stat().st_size > 0:
        print(f"[FOUND] {filename}")
        passed += 1
    else:
        print(f"[MISSING OR EMPTY] {filename}")
        failed += 1

print("\n" + "=" * 60)
print(f"Files found: {passed}")
print(f"Files missing or empty: {failed}")

if failed == 0:
    print("VALIDATION RESULT: ALL REQUIRED FILES FOUND")
else:
    print("VALIDATION RESULT: CHECK MISSING FILES")

print("=" * 60)