
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILES = {
    "IP Reputation": PROJECT_ROOT / "logs" / "ip_reputation_results.json",
    "Geographic Analysis": PROJECT_ROOT / "logs" / "ip_geographic_results.json",
    "IP Risk Classification": PROJECT_ROOT / "logs" / "ip_risk_classification.json",
    "Threat Intelligence": PROJECT_ROOT / "logs" / "ip_intelligence_results.json",
    "Malicious IP Patterns": PROJECT_ROOT / "logs" / "malicious_ip_patterns.json",
    "IP Intelligence Report": PROJECT_ROOT / "reports" / "ip_intelligence_report.txt"
}


def validate_file(name, path):
    print(f"\nChecking: {name}")

    if not path.exists():
        print("FAILED: File not found.")
        return False

    if path.suffix == ".json":
        try:
            with open(path, "r", encoding="utf-8") as file:
                json.load(file)
        except (json.JSONDecodeError, OSError) as error:
            print("FAILED:", error)
            return False

    elif path.stat().st_size == 0:
        print("FAILED: Report is empty.")
        return False

    print("PASSED: File exists and is readable.")
    print("Size:", path.stat().st_size, "bytes")
    return True


def main():
    print("=" * 55)
    print("SENTINELAI - IP INTELLIGENCE FINAL VALIDATION")
    print("=" * 55)

    passed = 0
    failed = 0

    for name, path in FILES.items():
        if validate_file(name, path):
            passed += 1
        else:
            failed += 1

    print("\n" + "=" * 55)
    print("FINAL VALIDATION SUMMARY")
    print("Passed:", passed)
    print("Failed:", failed)
    print("=" * 55)


if __name__ == "__main__":
    main()
