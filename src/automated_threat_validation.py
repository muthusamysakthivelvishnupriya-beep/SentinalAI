
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "Threat Scores": PROJECT_ROOT / "logs" / "automated_threat_scores.json",
    "Suspicious IP Results": PROJECT_ROOT / "logs" / "suspicious_ip_results.json",
    "Repeated Login Results": PROJECT_ROOT / "logs" / "repeated_login_results.json",
    "Threat Patterns": PROJECT_ROOT / "logs" / "threat_pattern_results.json",
    "Automated Alerts": PROJECT_ROOT / "logs" / "automated_threat_alerts.json"
}


def validate_json(name, path):
    print(f"\nChecking: {name}")

    if not path.exists():
        print("FAILED: File not found.")
        return False

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, (list, dict)):
            print("FAILED: Unexpected JSON structure.")
            return False

        print("PASSED: Valid JSON file.")
        print("Data type:", type(data).__name__)
        print("File size:", path.stat().st_size, "bytes")
        return True

    except (json.JSONDecodeError, OSError) as error:
        print("FAILED:", error)
        return False


def main():
    print("=" * 50)
    print("SENTINELAI - AUTOMATED THREAT VALIDATION")
    print("=" * 50)

    passed = 0
    failed = 0

    for name, path in FILES.items():
        if validate_json(name, path):
            passed += 1
        else:
            failed += 1

    print("\n" + "=" * 50)
    print("VALIDATION SUMMARY")
    print("Passed:", passed)
    print("Failed:", failed)
    print("=" * 50)


if __name__ == "__main__":
    main()
