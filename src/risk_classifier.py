
def classify_risk(failed_attempts):

    if failed_attempts >= 10:
        return "CRITICAL"

    elif failed_attempts >= 5:
        return "HIGH"

    elif failed_attempts >= 3:
        return "MEDIUM"

    elif failed_attempts >= 1:
        return "LOW"

    else:
        return "SAFE"


def test_risk_classification():

    test_values = [0, 1, 3, 5, 10, 15]

    print("=" * 45)
    print("   SENTINELAI IP RISK CLASSIFIER")
    print("=" * 45)

    for attempts in test_values:

        risk = classify_risk(attempts)

        print(
            f"Failed Attempts: {attempts:<3} "
            f"| Risk Level: {risk}"
        )

    print("=" * 45)


if __name__ == "__main__":
    test_risk_classification()
