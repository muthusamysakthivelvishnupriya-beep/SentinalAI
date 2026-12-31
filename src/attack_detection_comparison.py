import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILES = {
    "severity_evaluation": PROJECT_ROOT / "reports" / "attack_severity_evaluation.json",
    "repeated_login": PROJECT_ROOT / "reports" / "repeated_login_test_results.json",
    "suspicious_activity": PROJECT_ROOT / "reports" / "suspicious_activity_test_results.json"
}

OUTPUT_FILE = PROJECT_ROOT / "reports" / "attack_detection_comparison.json"


def load_json(path):
    if not path.exists():
        print("Missing file:", path.name)
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Could not read", path.name, error)
        return None


def main():
    print("=" * 55)
    print("SENTINELAI ATTACK DETECTION COMPARISON")
    print("=" * 55)

    datasets = {
        name: load_json(path)
        for name, path in INPUT_FILES.items()
    }

    if any(data is None for data in datasets.values()):
        print("ERROR: Generate all previous test reports first.")
        return

    severity = datasets["severity_evaluation"]
    repeated = datasets["repeated_login"]
    suspicious = datasets["suspicious_activity"]

    repeated_map = {
        item.get("scenario_id"): item
        for item in repeated
        if isinstance(item, dict)
    }

    suspicious_map = {
        item.get("scenario_id"): item
        for item in suspicious
        if isinstance(item, dict)
    }

    comparison = []

    for item in severity:
        if not isinstance(item, dict):
            continue

        scenario_id = item.get("scenario_id")

        login_result = repeated_map.get(scenario_id, {})
        suspicious_result = suspicious_map.get(scenario_id, {})

        comparison.append({
            "scenario_id": scenario_id,
            "scenario_name": item.get("scenario_name"),
            "severity": item.get("severity"),
            "evaluation_score": item.get("evaluation_score"),
            "repeated_login_detected": login_result.get(
                "repeated_login_detected", False
            ),
            "suspicious_activity_detected": suspicious_result.get(
                "suspicious_activity_detected", False
            )
        })

    summary = {
        "total_scenarios": len(comparison),
        "repeated_login_detections": sum(
            1 for item in comparison if item["repeated_login_detected"]
        ),
        "suspicious_activity_detections": sum(
            1 for item in comparison if item["suspicious_activity_detected"]
        ),
        "severity_distribution": dict(
            Counter(item["severity"] for item in comparison)
        ),
        "comparison_results": comparison
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("Total scenarios:", summary["total_scenarios"])
    print("Repeated login detections:", summary["repeated_login_detections"])
    print("Suspicious activity detections:", summary["suspicious_activity_detections"])
    print("Comparison saved:", OUTPUT_FILE)
    print("=" * 55)


if __name__ == "__main__":
    main()