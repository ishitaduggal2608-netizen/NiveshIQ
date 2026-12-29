
from pathlib import Path
import joblib


PROJECT_ROOT = Path(__file__).resolve().parents[3]

MODEL_PATH = (
    PROJECT_ROOT
    / "trained_models"
    / "scam_message_pipeline.joblib"
)


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained scam detection model not found. "
            "Train the model first."
        )

    return joblib.load(MODEL_PATH)


model = load_model()


def predict_message(message: str):
    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]
    classes = model.classes_

    probability_map = dict(zip(classes, probabilities))

    spam_probability = float(probability_map.get("spam", 0.0))
    ham_probability = float(probability_map.get("ham", 0.0))

    return {
        "prediction": prediction,
        "spam_probability": spam_probability,
        "ham_probability": ham_probability
    }
