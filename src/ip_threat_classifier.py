
from ip_reputation_analyzer import analyze_ip_reputation


def classify_ip_threats():

    print("\n====================================")
    print(" SENTINELAI IP THREAT CLASSIFIER")
    print("====================================")

    ip_results = analyze_ip_reputation()

    if not ip_results:
        print("\nNo IP records available.")
        return []

    classified_ips = []

    for item in ip_results:

        reputation = item["reputation"]

        if reputation == "CRITICAL":
            category = "Severe Suspicious Activity"

        elif reputation == "HIGH":
            category = "High Risk Activity"

        elif reputation == "MEDIUM":
            category = "Moderate Risk Activity"

        else:
            category = "Low Risk Activity"

        result = {
            "ip_address": item["ip_address"],
            "failed_attempts": item["failed_attempts"],
            "reputation": reputation,
            "threat_category": category
        }

        classified_ips.append(result)

        print("\nIP Address:", result["ip_address"])
        print("Reputation:", result["reputation"])
        print("Threat Category:", result["threat_category"])

    print("\nTotal classified IPs:", len(classified_ips))
    print("\nIP threat classification completed!")

    return classified_ips


if __name__ == "__main__":
    classify_ip_threats()
