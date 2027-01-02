
import csv
import sys
from pathlib import Path
from urllib.parse import urlparse

import joblib
import pandas as pd
import tldextract

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline

PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT_ROOT))

from app.ml.url_detection.feature_extraction import extract_url_features

DATASET_FILE = PROJECT_ROOT / "datasets" / "urls" / "url_training_dataset.csv"
MODEL_DIR = PROJECT_ROOT / "trained_models"
MODEL_FILE = MODEL_DIR / "url_detection_pipeline.joblib"


def get_registered_domain(url):
    hostname = urlparse(url).hostname or ""
    extracted = tldextract.extract(hostname)

    return (
        extracted.top_domain_under_public_suffix
        or hostname.lower()
    )


def load_training_data():
    if not DATASET_FILE.exists():
        raise FileNotFoundError(
            "Run prepare_dataset.py before training."
        )

    features = []
    labels = []
    groups = []

    with open(DATASET_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            url = row["url"]
            features.append(extract_url_features(url))
            labels.append(int(row["label"]))
            groups.append(get_registered_domain(url))

    return pd.DataFrame(features), labels, groups


def train_model():
    print("Loading URL dataset...")
    X, y, groups = load_training_data()

    print("Total samples:", len(X))
    print("Unique registered domains:", len(set(groups)))

    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.2,
        random_state=42
    )

    train_indices, test_indices = next(
        splitter.split(X, y, groups=groups)
    )

    X_train = X.iloc[train_indices]
    X_test = X.iloc[test_indices]

    y_train = [y[i] for i in train_indices]
    y_test = [y[i] for i in test_indices]

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print(
        "Domain overlap:",
        len(set(groups[i] for i in train_indices) &
            set(groups[i] for i in test_indices))
    )

    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("classifier", RandomForestClassifier(
            n_estimators=150,
            max_depth=15,
            min_samples_leaf=2,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])

    print("\nTraining model...")
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nDomain-separated classification report:")
    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        target_names=[
            "Candidate benign",
            "Malicious indicator"
        ],
        zero_division=0
    ))

    print("Confusion matrix:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_FILE)

    print("\nModel saved at:", MODEL_FILE)


if __name__ == "__main__":
    train_model()
