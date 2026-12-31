
from ai_threat_detector import load_model, predict_login_activity
from ai_severity_classifier import classify_ai_severity


def analyze_login(failed_attempts, login_hour, unique_ips, login_frequency):

    model = load_model()

    if model is None:
        print("AI model unavailable!")
        return None

    input_data = [[
        failed_attempts,
        login_hour,
        unique_ips,
        login_frequency
    ]]

    import pandas as pd

    features = pd.DataFrame(
        input_data,
        columns=[
            "failed_attempts",
            "login_hour",
            "unique_ips",
            "login_frequency"
        ]
    )

    probabilities = model.predict_proba(features)[0]

    attack_probability = float(probabilities[1]) * 100

    prediction = predict_login_activity(
        model,
        failed_attempts,
        login_hour,
        unique_ips,
        login_frequency
    )

    severity = classify_ai_severity(attack_probability)

    print("\n========== SECURITY ANALYSIS ==========")
    print(f"AI Result: {prediction['result']}")
    print(f"Attack Probability: {attack_probability:.2f}%")
    print(f"Threat Severity: {severity['severity']}")
    print("=======================================")

    return {
        "prediction": prediction["result"],
        "attack_probability": round(attack_probability, 2),
        "severity": severity["severity"]
    }


if __name__ == "__main__":

    analyze_login(
        failed_attempts=10,
        login_hour=2,
        unique_ips=5,
        login_frequency=20
    )
