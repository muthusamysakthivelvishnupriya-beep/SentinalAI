
import json
from pathlib import Path
import ipaddress

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATABASE_FILE = PROJECT_ROOT / "data" / "ip_threat_database.json"
RISK_FILE = PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
ENRICHED_FILE = PROJECT_ROOT / "logs" / "ai_threat_intelligence_enriched.json"

OUTPUT_FILE = PROJECT_ROOT / "logs" / "ip_threat_integration_test.json"


def load_json(path):

    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


def run_ip_integration_test():

    print("\n======================================")
    print(" SENTINELAI - IP THREAT INTEGRATION TEST")
    print("======================================")

    sources = {
        "IP Threat Database": DATABASE_FILE,
        "AI Threat Scores": RISK_FILE,
        "AI Threat Intelligence": ENRICHED_FILE
    }

    results = []
    loaded = {}

    for name, path in sources.items():

        data = load_json(path)
        valid = isinstance(data, list)

        results.append({
            "module": name,
            "status": "PASSED" if valid else "FAILED"
        })

        if valid:
            loaded[name] = data

        print(f"[{'PASSED' if valid else 'FAILED'}] {name}")

    database = loaded.get("IP Threat Database", [])
    invalid_ips = []

    for record in database:

        if not isinstance(record, dict):
            invalid_ips.append("Invalid record")
            continue

        ip = record.get("ip_address")

        try:
            ipaddress.ip_address(ip)
        except (ValueError, TypeError):
            invalid_ips.append(str(ip))

    enriched = loaded.get("AI Threat Intelligence", [])
    matched = sum(
        1 for item in enriched
        if isinstance(item, dict)
        and item.get("threat_database_match") is True
    )

    summary = {
        "test_name": "IP Threat Integration Test",
        "modules_passed": sum(
            item["status"] == "PASSED" for item in results
        ),
        "modules_failed": sum(
            item["status"] == "FAILED" for item in results
        ),
        "database_records": len(database),
        "invalid_ip_records": len(invalid_ips),
        "invalid_ips": invalid_ips,
        "ai_database_matches": matched,
        "module_results": results
    }

    summary["overall_status"] = (
        "PASSED"
        if summary["modules_failed"] == 0
        and not invalid_ips
        else "NEEDS REVIEW"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nIP INTEGRATION SUMMARY")
    print("-" * 40)
    print("Database records:", len(database))
    print("Invalid IP records:", len(invalid_ips))
    print("AI database matches:", matched)
    print("Overall status:", summary["overall_status"])
    print("\nSaved at:", OUTPUT_FILE)


if __name__ == "__main__":
    run_ip_integration_test()
