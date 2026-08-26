import os
import joblib
import numpy as np
from core.schema import PredictRequest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")

# Models load karein (ensure karein artifacts ke naam champion_model.pkl / challenger_model.pkl hain)
champion_path = os.path.join(MODELS_DIR, "champion_model.pkl")
challenger_path = os.path.join(MODELS_DIR, "challenger_model.pkl")

# Agar model names simple 'champion.pkl' hain toh waise adjust karein:
if not os.path.exists(champion_path) and os.path.exists(os.path.join(MODELS_DIR, "champion.pkl")):
    champion_path = os.path.join(MODELS_DIR, "champion.pkl")
    challenger_path = os.path.join(MODELS_DIR, "challenger.pkl")

champion_model = joblib.load(champion_path)
challenger_model = joblib.load(challenger_path)


def run_prediction(data: PredictRequest, model_used: str):
    model = challenger_model if model_used.lower() == "challenger" else champion_model

    features = np.array([[data.Age, data.EstimatedSalary]])

    prediction = int(model.predict(features)[0])

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(features)[0].tolist()
    else:
        probabilities = [1.0 if prediction == 1 else 0.0]

    return prediction, probabilities