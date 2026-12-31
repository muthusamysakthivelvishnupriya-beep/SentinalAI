
from ip_threat_scoring_engine import calculate_threat_score


def classify_threat_priority():

    print("\n====================================")
    print(" SENTINELAI - THREAT PRIORITY")
    print("====================================")

    records = calculate_threat_score()

    if not records:
        print("No threat records available!")
        return []

    priority_order = {
        "CRITICAL": 1,
        "HIGH": 2,
        "MEDIUM": 3,
        "LOW": 4
    }

    for record in records:

        category = record["risk_category"]

        if category == "CRITICAL":
            priority = "IMMEDIATE ACTION"
        elif category == "HIGH":
            priority = "HIGH PRIORITY"
        elif category == "MEDIUM":
            priority = "MODERATE PRIORITY"
        else:
            priority = "LOW PRIORITY"

        record["priority"] = priority

    records.sort(
        key=lambda item: priority_order.get(
            item["risk_category"], 5
        )
    )

    print("\nTHREAT PRIORITY LIST")
    print("-" * 40)

    for record in records:

        print("IP Address:", record["ip_address"])
        print("Risk Score:", record["total_score"])
        print("Risk Category:", record["risk_category"])
        print("Priority:", record["priority"])
        print("-" * 40)

    print("Priority classification completed!")

    return records


if __name__ == "__main__":
    classify_threat_priority()
