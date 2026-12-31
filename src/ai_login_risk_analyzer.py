
from ai_security_engine import analyze_login


def analyze_login_risk(
    failed_attempts,
    login_hour,
    unique_ips,
    login_frequency
):

    print("\n====================================")
    print(" SENTINELAI AI LOGIN RISK ANALYZER")
    print("====================================")

    result = analyze_login(
        failed_attempts=failed_attempts,
        login_hour=login_hour,
        unique_ips=unique_ips,
        login_frequency=login_frequency
    )

    print("\nAI Prediction:", result["prediction"])
    print("Attack Probability:", result["attack_probability"], "%")
    print("Threat Severity:", result["severity"])

    return result


if __name__ == "__main__":

    analyze_login_risk(
        failed_attempts=8,
        login_hour=3,
        unique_ips=4,
        login_frequency=18
    )
