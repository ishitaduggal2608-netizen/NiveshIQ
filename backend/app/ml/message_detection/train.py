
from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATASET_PATH = (
    PROJECT_ROOT / "datasets" / "messages"
    / "SMSSpamCollection.tsv"
)

MODEL_DIR = PROJECT_ROOT / "trained_models"

MODEL_PATH = MODEL_DIR / "scam_message_pipeline.joblib"


def load_dataset():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            "Dataset not found. Run download_sms_dataset.py first."
        )

    data = pd.read_csv(
        DATASET_PATH,
        sep="\t",
        header=None,
        names=["label", "message"],
        encoding="latin-1"
    )

    data = data.dropna(subset=["label", "message"])

    data["label"] = data["label"].str.strip().str.lower()
    data["message"] = data["message"].astype(str).str.strip()

    data = data[
        data["label"].isin(["ham", "spam"])
        & (data["message"] != "")
    ]

    data = data.drop_duplicates(subset=["message"])

    return data


def train_model():
    data = load_dataset()

    X = data["message"]
    y = data["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                stop_words="english",
                ngram_range=(1, 2),
                max_features=10000,
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            )
        )
    ])

    print("Training scam message classifier...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nDataset size:", len(data))
    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print("\nAccuracy:", accuracy_score(y_test, predictions))

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=["ham", "spam"],
            zero_division=0
        )
    )

    print("Confusion Matrix:")
    print(
        confusion_matrix(
            y_test,
            predictions,
            labels=["ham", "spam"]
        )
    )

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, MODEL_PATH)

    print("\nModel saved successfully!")
    print("Location:", MODEL_PATH)


if __name__ == "__main__":
    train_model()
