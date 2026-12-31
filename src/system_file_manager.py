from pathlib import Path
import json

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DIRECTORIES = [
    "config",
    "src",
    "dashboard",
    "reports",
    "logs",
    "data"
]

def get_project_summary():
    summary = {}

    for folder in DIRECTORIES:
        folder_path = PROJECT_ROOT / folder

        if not folder_path.exists():
            summary[folder] = {
                "exists": False,
                "python_files": 0,
                "json_files": 0
            }
            continue

        summary[folder] = {
            "exists": True,
            "python_files": len(list(folder_path.rglob("*.py"))),
            "json_files": len(list(folder_path.rglob("*.json")))
        }

    return summary

if __name__ == "__main__":
    print("=" * 55)
    print("SENTINELAI CENTRAL FILE MANAGER")
    print("=" * 55)

    summary = get_project_summary()

    for folder, details in summary.items():
        print(f"\nFolder: {folder}")
        print(f"Exists: {details['exists']}")
        print(f"Python files: {details['python_files']}")
        print(f"JSON files: {details['json_files']}")

    output_file = PROJECT_ROOT / "reports" / "system_file_summary.json"
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nSummary saved to:", output_file)
    print("=" * 55)