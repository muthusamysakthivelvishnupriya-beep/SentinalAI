
import subprocess
import sys

modules = [
    "src/log_analyzer.py",
    "src/threat_detector.py",
    "src/alert_generator.py",
    "src/ip_analyzer.py",
    "src/security_analyzer.py",
    "src/repeated_threat_detector.py",
    "src/risk_report_generator.py",
    "src/security_statistics.py",
    "src/alert_priority.py",
    "src/alert_validator.py",
    "src/event_timeline.py"
]

print("=" * 50)
print("       SENTINELAI DAY 2 INTEGRATION TEST")
print("=" * 50)

for module in modules:
    print(f"\nRunning: {module}")

    result = subprocess.run(
        [sys.executable, module],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("STATUS: SUCCESS")
    else:
        print("STATUS: FAILED")
        print(result.stderr)

print("\nDay 2 integration test completed.")
print("=" * 50)
