import os
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


DATA_PATH = "data/network_traffic.csv"
MODEL_PATH = "models/intrusion_detection_model.pkl"


def load_data(path):
    return pd.read_csv(path)


def train_model(df):
    X = df.drop("label", axis=1)
    y = df["label"]

    categorical_features = ["protocol", "service"]

    numeric_features = [
        "duration",
        "src_bytes",
        "dst_bytes",
        "failed_logins",
        "connection_count",
        "same_srv_rate"
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_features),
            ("numeric", "passthrough", numeric_features)
        ]
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model)
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1_score": f1_score(y_test, y_pred),
        "confusion_matrix": confusion_matrix(y_test, y_pred).tolist()
    }

    return pipeline, metrics


def save_model(model, path):
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, path)


if __name__ == "__main__":
    df = load_data(DATA_PATH)

    model, metrics = train_model(df)

    save_model(model, MODEL_PATH)

    print("Model trained successfully.")
    print(f"Model saved to: {MODEL_PATH}")

    print("\nEvaluation Metrics:")
    for metric, value in metrics.items():
        print(f"{metric}: {value}")