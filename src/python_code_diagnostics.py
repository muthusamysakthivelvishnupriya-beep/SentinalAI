import ast
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCAN_DIRECTORIES = [
    "src",
    "dashboard",
    "reports",
    "config"
]

IGNORED_DIRECTORIES = {
    "__pycache__",
    "venv",
    ".git"
}


def scan_python_files():
    results = []

    for directory in SCAN_DIRECTORIES:
        folder = PROJECT_ROOT / directory

        if not folder.exists():
            continue

        for file_path in folder.rglob("*.py"):

            if any(part in IGNORED_DIRECTORIES for part in file_path.parts):
                continue

            try:
                source = file_path.read_text(encoding="utf-8")
                ast.parse(source)

                results.append({
                    "file": str(file_path.relative_to(PROJECT_ROOT)),
                    "status": "VALID",
                    "error": None
                })

            except SyntaxError as error:
                results.append({
                    "file": str(file_path.relative_to(PROJECT_ROOT)),
                    "status": "INVALID",
                    "error": f"Line {error.lineno}: {error.msg}"
                })

            except (UnicodeDecodeError, OSError) as error:
                results.append({
                    "file": str(file_path.relative_to(PROJECT_ROOT)),
                    "status": "ERROR",
                    "error": str(error)
                })

    return results


def main():
    print("=" * 55)
    print("SENTINELAI PYTHON CODE DIAGNOSTICS")
    print("=" * 55)

    results = scan_python_files()

    valid = sum(item["status"] == "VALID" for item in results)
    invalid = sum(item["status"] == "INVALID" for item in results)
    errors = sum(item["status"] == "ERROR" for item in results)

    for item in results:
        print(f"[{item['status']}] {item['file']}")

        if item["error"]:
            print("   ", item["error"])

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_files": len(results),
        "valid_files": valid,
        "invalid_files": invalid,
        "error_files": errors,
        "results": results
    }

    output = PROJECT_ROOT / "reports" / "python_code_diagnostics.json"
    output.parent.mkdir(parents=True, exist_ok=True)

    with open(output, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nTotal Python files:", len(results))
    print("Valid:", valid)
    print("Invalid:", invalid)
    print("Read errors:", errors)
    print("Report saved:", output)
    print("=" * 55)


if __name__ == "__main__":
    main()