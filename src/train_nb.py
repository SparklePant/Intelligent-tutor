from pathlib import Path
import joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from data_utils import load_dataset, split_dataset

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "results" / "naive_bayes_pipeline.joblib"


def build_pipeline():
    return Pipeline(
        steps=[
            ("vectorizer", CountVectorizer(lowercase=True, stop_words="english")),
            ("classifier", MultinomialNB()),
        ]
    )


def main():
    df = load_dataset()
    x_train, x_test, y_train, y_test = split_dataset(df)

    pipeline = build_pipeline()
    pipeline.fit(x_train, y_train)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    print(f"Saved trained model to: {MODEL_PATH}")


if __name__ == "__main__":
    main()