
def classify_ai_severity(attack_probability):

    if attack_probability < 0 or attack_probability > 100:
        raise ValueError("Probability must be between 0 and 100.")

    if attack_probability >= 85:
        severity = "CRITICAL"

    elif attack_probability >= 65:
        severity = "HIGH"

    elif attack_probability >= 40:
        severity = "MEDIUM"

    else:
        severity = "LOW"

    return {
        "severity": severity,
        "attack_probability": round(attack_probability, 2)
    }


if __name__ == "__main__":

    test_values = [95, 75, 50, 20]

    print("\n===== SENTINELAI AI SEVERITY TEST =====")

    for probability in test_values:

        result = classify_ai_severity(probability)

        print(
            f"Attack Probability: {result['attack_probability']}% "
            f"| Severity: {result['severity']}"
        )
