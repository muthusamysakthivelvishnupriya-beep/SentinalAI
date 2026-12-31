
from advanced_ip_risk_classifier import classify_ip_risk


def detect_suspicious_ips():

    print("\n====================================")
    print(" SENTINELAI - SUSPICIOUS IP DETECTOR")
    print("====================================")

    records = classify_ip_risk()

    if not records:
        print("\nNo IP records available.")
        return []

    suspicious_ips = [
        record for record in records
        if record["risk_score"] >= 65
    ]

    print("\nSUSPICIOUS IP ADDRESSES")
    print("-" * 40)

    if not suspicious_ips:
        print("No suspicious IP addresses detected.")

    else:
        for record in suspicious_ips:

            print("IP Address:", record["ip_address"])
            print("Risk Score:", record["risk_score"])
            print("Risk Category:", record["risk_category"])
            print("-" * 40)

    print("Total suspicious IPs:", len(suspicious_ips))

    return suspicious_ips


if __name__ == "__main__":
    detect_suspicious_ips()
