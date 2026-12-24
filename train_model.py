
import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from utils.feature_extraction import extract_features


DATASET_PATH = "data/PhiUSIIL_Phishing_URL_Dataset.csv"
MODEL_PATH = "model/phishing_model.pkl"


def train_model():
    print("Loading dataset...")

    df = pd.read_csv(DATASET_PATH)

    # Keep only the URL and target label.
    df = df[["URL", "label"]].dropna()

    # Remove duplicate URLs.
    df = df.drop_duplicates(subset="URL").reset_index(drop=True)

    print("Clean dataset size:", len(df))

    # Extract URL features.
    print("Extracting URL features...")

    features = pd.DataFrame(
        [extract_features(url) for url in df["URL"]]
    )

    # Dataset mapping: 0 = phishing, 1 = legitimate.
    X = features
    y = df["label"].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Training Random Forest model...")

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nMODEL EVALUATION")
    print("-------------------------")
    print("Accuracy:", accuracy_score(y_test, predictions))
    print("Precision:", precision_score(y_test, predictions, pos_label=0))
    print("Recall:", recall_score(y_test, predictions, pos_label=0))
    print("F1-score:", f1_score(y_test, predictions, pos_label=0))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            target_names=["Phishing", "Legitimate"]
        )
    )

    os.makedirs("model", exist_ok=True)

    joblib.dump(
        {
            "model": model,
            "feature_names": list(X.columns),
            "label_mapping": {
                0: "Phishing",
                1: "Legitimate"
            }
        },
        MODEL_PATH
    )

    print("\nModel saved successfully:", MODEL_PATH)


if __name__ == "__main__":
    train_model()
