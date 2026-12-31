
import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

DATA_FILE = Path("data/ai_training_data.csv")
MODEL_FILE = Path("data/sentinelai_model.pkl")

FEATURES = [
    "failed_attempts",
    "login_hour",
    "unique_ips",
    "login_frequency"
]


def train_model():

    if not DATA_FILE.exists():
        print("Training dataset not found!")
        return None

    data = pd.read_csv(DATA_FILE)

    X = data[FEATURES]
    y = data["is_attack"]

    if len(data) < 5 or y.nunique() < 2:
        print("Insufficient training data!")
        return None

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.30,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n========== SENTINELAI AI ==========")
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print(classification_report(
        y_test, predictions, zero_division=0
    ))

    MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_FILE)

    print(f"AI model saved successfully: {MODEL_FILE}")

    return model


def load_model():

    if not MODEL_FILE.exists():
        print("Saved model not found. Training a new model...")
        return train_model()

    model = joblib.load(MODEL_FILE)
    print("Saved SentinelAI AI model loaded successfully!")

    return model


def predict_login_activity(
    model,
    failed_attempts,
    login_hour,
    unique_ips,
    login_frequency
):

    input_data = pd.DataFrame([{
        "failed_attempts": failed_attempts,
        "login_hour": login_hour,
        "unique_ips": unique_ips,
        "login_frequency": login_frequency
    }])

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    result = (
        "SIMULATED ATTACK PATTERN"
        if prediction == 1
        else "NORMAL LOGIN PATTERN"
    )

    print("\n========== AI PREDICTION ==========")
    print(f"Result: {result}")
    print(f"Confidence: {confidence:.2f}%")
    print("===================================")

    return {
        "prediction": int(prediction),
        "result": result,
        "confidence": round(float(confidence), 2)
    }


if __name__ == "__main__":

    model = load_model()

    if model is not None:

        predict_login_activity(
            model,
            failed_attempts=10,
            login_hour=2,
            unique_ips=5,
            login_frequency=20
        )

        predict_login_activity(
            model,
            failed_attempts=0,
            login_hour=10,
            unique_ips=1,
            login_frequency=2
        )
