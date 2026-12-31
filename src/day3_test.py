
import subprocess
import sys

modules = [
    "src/activity_monitor.py",
    "src/process_monitor.py",
    "src/process_analyzer.py",
    "src/network_monitor.py",
    "src/network_statistics.py",
    "src/activity_logger.py",
    "src/system_health_report.py",
    "src/network_interface_monitor.py",
    "src/network_risk_analyzer.py",
    "src/process_risk_report.py",
    "src/network_event_logger.py",
    "src/system_health_analyzer.py",
    "src/monitoring_summary.py"
]

print("=" * 55)
print("       SENTINELAI DAY 3 INTEGRATION TEST")
print("=" * 55)

successful = 0
failed = 0

for module in modules:

    print("\nTesting:", module)

    result = subprocess.run(
        [sys.executable, module],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("STATUS: SUCCESS")
        successful += 1
    else:
        print("STATUS: FAILED")
        print(result.stderr)
        failed += 1

print("\n" + "=" * 55)
print("TOTAL MODULES:", len(modules))
print("SUCCESSFUL:", successful)
print("FAILED:", failed)
print("=" * 55)

if failed == 0:
    print("DAY 3 INTEGRATION TEST PASSED!")
else:
    print("DAY 3 INTEGRATION TEST NEEDS FIXING.")
