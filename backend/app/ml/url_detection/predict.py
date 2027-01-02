
from pathlib import Path

import joblib
import pandas as pd

from app.ml.url_detection.feature_extraction import extract_url_features


PROJECT_ROOT = Path(__file__).resolve().parents[3]

MODEL_FILE = (
    PROJECT_ROOT
    / "trained_models"
    / "url_detection_pipeline.joblib"
)

_model = None


def get_model():
    global _model

    if _model is None:
        if not MODEL_FILE.exists():
            raise FileNotFoundError(
                "URL detection model not found. Train the model first."
            )

        _model = joblib.load(MODEL_FILE)

    return _model


def predict_url(url: str):
    features = extract_url_features(url)

    # Convert feature dictionary into a one-row DataFrame.
    feature_data = pd.DataFrame([features])

    model = get_model()

    prediction = int(model.predict(feature_data)[0])

    probabilities = model.predict_proba(feature_data)[0]

    probability_map = dict(
        zip(model.classes_, probabilities)
    )

    return {
        "prediction": prediction,
        "malicious_probability": round(
            float(probability_map.get(1, 0.0)), 4
        ),
        "benign_probability": round(
            float(probability_map.get(0, 0.0)), 4
        )
    }
