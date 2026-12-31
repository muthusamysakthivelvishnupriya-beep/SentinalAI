import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCAN_DIRECTORIES = [
    "logs",
    "data",
    "reports"
]

IGNORED_DIRECTORIES = {
    "__pycache__",
    "venv",
    ".git"
}


def scan_json_files():
    results = []

    for directory in SCAN_DIRECTORIES:
        folder = PROJECT_ROOT / directory

        if not folder.exists():
            continue

        for file_path in folder.rglob("*.json"):

            if any(part in IGNORED_DIRECTORIES for part in file_path.parts):
                continue

            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    data = json.load(file)

                results.append({
                    "file": str(file_path.relative_to(PROJECT_ROOT)),
                    "status": "VALID",
                    "data_type": type(data).__name__,
                    "error": None
                })

            except json.JSONDecodeError as error:
                results.append({
                    "file": str(file_path.relative_to(PROJECT_ROOT)),
                    "status": "INVALID_JSON",
                    "data_type": None,
                    "error": f"Line {error.lineno}: {error.msg}"
                })

            except (UnicodeDecodeError, OSError) as error:
                results.append({
                    "file": str(file_path.relative_to(PROJECT_ROOT)),
                    "status": "READ_ERROR",
                    "data_type": None,
                    "error": str(error)
                })

    return results


def main():
    print("=" * 55)
    print("SENTINELAI JSON DATA INTEGRITY CHECKER")
    print("=" * 55)

    results = scan_json_files()

    valid = sum(item["status"] == "VALID" for item in results)
    invalid = sum(item["status"] == "INVALID_JSON" for item in results)
    errors = sum(item["status"] == "READ_ERROR" for item in results)

    for item in results:
        print(f"[{item['status']}] {item['file']}")

        if item["error"]:
            print("   ", item["error"])

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_files": len(results),
        "valid_files": valid,
        "invalid_files": invalid,
        "read_errors": errors,
        "results": results
    }

    output = PROJECT_ROOT / "reports" / "json_integrity_report.json"
    output.parent.mkdir(parents=True, exist_ok=True)

    with open(output, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nTotal JSON files:", len(results))
    print("Valid:", valid)
    print("Invalid:", invalid)
    print("Read errors:", errors)
    print("Report saved:", output)
    print("=" * 55)


if __name__ == "__main__":
    main()