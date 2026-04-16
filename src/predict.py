from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "results" / "naive_bayes_pipeline.joblib"


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Trained model not found at {MODEL_PATH}. Run 'python src/train_nb.py' first."
        )
    return joblib.load(MODEL_PATH)


def predict_intent(text):
    model = load_model()
    prediction = model.predict([text])[0]
    return str(prediction)