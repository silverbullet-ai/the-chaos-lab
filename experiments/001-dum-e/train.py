import json
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score


# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "intents.json"
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "intent_classifier.joblib"


# --------------------------------------------------
# 2. Load training data
# --------------------------------------------------

def load_training_data():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    patterns = []
    labels = []

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            patterns.append(pattern)
            labels.append(intent["tag"])

    return patterns, labels


# --------------------------------------------------
# 3. Build the machine learning pipeline
# --------------------------------------------------

def build_model():
    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2)
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                random_state=42
            )
        )
    ])

    return model


# --------------------------------------------------
# 4. Train the model
# --------------------------------------------------

def train_model():
    print("\nDUM-E: Initialising artificial brain...")

    patterns, labels = load_training_data()

    print(f"Training examples: {len(patterns)}")
    print(f"Intent categories: {len(set(labels))}")

    model = build_model()

    model.fit(patterns, labels)

    # Training accuracy is a basic sanity check,
    # not a measure of performance on unseen messages.
    predictions = model.predict(patterns)
    accuracy = accuracy_score(labels, predictions)

    print(f"\nTraining accuracy: {accuracy:.2%}")

    # Save trained model
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, MODEL_PATH)

    print(f"\nArtificial brain saved to: {MODEL_PATH}")
    print("DUM-E's brain transplant is complete!")


# --------------------------------------------------
# 5. Entry point
# --------------------------------------------------

if __name__ == "__main__":
    train_model()
