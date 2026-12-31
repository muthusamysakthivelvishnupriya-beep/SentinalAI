
from ai_threat_detector import load_model, predict_login_activity

print("\n================================")
print(" SENTINELAI MODEL LOADING TEST")
print("================================")

model = load_model()

if model is not None:

    print("\nTesting saved model...")

    result = predict_login_activity(
        model,
        failed_attempts=8,
        login_hour=3,
        unique_ips=4,
        login_frequency=18
    )

    print("\nTest completed successfully!")
    print("Prediction:", result["result"])
    print("Confidence:", result["confidence"], "%")

else:
    print("Model loading failed!")
