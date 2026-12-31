
from collections import Counter

from ip_threat_scoring_engine import calculate_threat_score


def generate_ip_risk_summary():

    print("\n======================================")
    print(" SENTINELAI - IP RISK SUMMARY")
    print("======================================")

    records = calculate_threat_score()

    if not records:
        print("No IP risk records available!")
        return

    total_ips = len(records)

    risk_counts = Counter(
        record.get("risk_category", "UNKNOWN")
        for record in records
    )

    total_score = sum(
        record.get("risk_score", 0)
        for record in records
    )

    average_score = total_score / total_ips

    highest_risk = max(
        records,
        key=lambda record: record.get("risk_score", 0)
    )

    print("\nTOTAL IP ADDRESSES:", total_ips)

    print("\nRISK DISTRIBUTION")
    print("------------------------------")

    for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
        print(f"{level}: {risk_counts.get(level, 0)}")

    print("\nAVERAGE THREAT SCORE:", round(average_score, 2))

    print("\nHIGHEST RISK IP")
    print("------------------------------")
    print("IP Address:", highest_risk.get("ip_address", "Unknown"))
    print("Risk Score:", highest_risk.get("risk_score", 0))
    print("Risk Category:", highest_risk.get("risk_category", "Unknown"))

    print("\nIP RISK SUMMARY GENERATED SUCCESSFULLY!")


if __name__ == "__main__":
    generate_ip_risk_summary()
