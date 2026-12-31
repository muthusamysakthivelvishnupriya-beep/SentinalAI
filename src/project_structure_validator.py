from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DIRECTORIES = [
    "config",
    "src",
    "dashboard",
    "reports",
    "logs",
    "data"
]

print("=" * 55)
print("SENTINELAI PROJECT STRUCTURE VALIDATOR")
print("=" * 55)

passed = 0
failed = 0

for folder in REQUIRED_DIRECTORIES:
    path = PROJECT_ROOT / folder

    if path.is_dir():
        print(f"[FOUND] {folder}")
        passed += 1
    else:
        print(f"[MISSING] {folder}")
        failed += 1

print("\n" + "=" * 55)
print(f"Directories found: {passed}")
print(f"Directories missing: {failed}")

if failed == 0:
    print("STRUCTURE RESULT: VALID")
else:
    print("STRUCTURE RESULT: INCOMPLETE")

print("=" * 55)