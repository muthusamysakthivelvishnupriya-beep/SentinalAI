import ast
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCAN_DIRECTORIES = [
    PROJECT_ROOT / "src",
    PROJECT_ROOT / "dashboard",
    PROJECT_ROOT / "reports",
    PROJECT_ROOT / "config"
]

print("=" * 55)
print("SENTINELAI SYSTEM MODULE SCANNER")
print("=" * 55)

total = 0
valid = 0
invalid = 0

for directory in SCAN_DIRECTORIES:
    if not directory.exists():
        print(f"\nMissing directory: {directory.name}")
        continue

    print(f"\nScanning: {directory.name}")

    for file_path in directory.rglob("*.py"):
        if "__pycache__" in file_path.parts:
            continue

        total += 1

        try:
            source = file_path.read_text(encoding="utf-8")
            ast.parse(source)

            valid += 1
            print(f"[VALID] {file_path.relative_to(PROJECT_ROOT)}")

        except (SyntaxError, UnicodeDecodeError, OSError) as error:
            invalid += 1
            print(f"[INVALID] {file_path.relative_to(PROJECT_ROOT)}")
            print(f"         {error}")

print("\n" + "=" * 55)
print(f"Total Python files: {total}")
print(f"Valid files: {valid}")
print(f"Invalid files: {invalid}")

if invalid == 0:
    print("SCAN RESULT: NO SYNTAX ERRORS FOUND")
else:
    print("SCAN RESULT: FIX INVALID FILES")

print("=" * 55)