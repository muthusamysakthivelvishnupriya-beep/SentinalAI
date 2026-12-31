import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_FILE = (
    PROJECT_ROOT
    / "reports"
    / "sentinelai_final_security_summary.json"
)


def load_security_metrics():
    if not REPORT_FILE.exists():
        print("Security summary report not found.")
        return None

    try:
        with open(REPORT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error loading metrics: {error}")
        return None


def generate_metrics_cards():
    data = load_security_metrics()

    if data is None:
        return

    total = data.get("total_security_events", 0)
    risks = data.get("risk_distribution", {})
    ips = data.get("ip_event_statistics", {})

    high_risk = sum(
        count for level, count in risks.items()
        if level.upper() in ("HIGH", "CRITICAL")
    )

    unique_ips = len(ips)

    print("\n===== SENTINELAI SECURITY METRICS =====")

    cards = {
        "Total Security Events": total,
        "High/Critical Risk Events": high_risk,
        "Unique IP Addresses": unique_ips,
        "Risk Categories": len(risks)
    }

    for title, value in cards.items():
        print(f"\n{title}")
        print(f"Value: {value}")

    print("\nSecurity metrics cards generated successfully.")


if __name__ == "__main__":
    generate_metrics_cards()