import joblib

model = joblib.load("model.joblib")

def predict_intent(text):
    return model.predict([text])[0]