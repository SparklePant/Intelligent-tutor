import joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from data_utils import load_dataset, split_dataset

def train():
    df = load_dataset()
    X_train, X_test, y_train, y_test = split_dataset(df)

    model = Pipeline([
        ("vectorizer", CountVectorizer()),
        ("classifier", MultinomialNB())
    ])

    model.fit(X_train, y_train)
    joblib.dump(model, "model.joblib")
    print("Model saved!")

if __name__ == "__main__":
    train()