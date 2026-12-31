import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILES = [
    "logs/critical_threat_notifications.json",
    "logs/high_risk_notifications.json",
    "logs/advanced_notification_history.json",
    "logs/prioritized_security_alerts.json",
    "logs/email_notification_preview.json",
    "reports/advanced_notification_report.txt"
]

print("=" * 55)
print("SENTINELAI - DAY 25 FINAL VALIDATION")
print("=" * 55)

passed = 0
failed = 0

for filename in FILES:
    path = PROJECT_ROOT / filename

    if not path.exists():
        print(f"[MISSING] {filename}")
        failed += 1
        continue

    if path.stat().st_size == 0:
        print(f"[EMPTY] {filename}")
        failed += 1
        continue

    print(f"[FOUND] {filename}")
    passed += 1

print("\n" + "=" * 55)
print(f"Files found: {passed}")
print(f"Files missing or empty: {failed}")

if failed == 0:
    print("VALIDATION RESULT: ALL REQUIRED FILES FOUND")
else:
    print("VALIDATION RESULT: CHECK REQUIRED FILES")

print("=" * 55)