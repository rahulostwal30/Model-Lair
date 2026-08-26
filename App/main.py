from fastapi import FastAPI, HTTPException

from core.router import choose_model
from core.schema import FeedbackRequest, PredictRequest, PredictResponse
from services.logger import log_prediction, update_actual_outcome
from services.predictor import run_prediction

app = FastAPI(title="Champion vs Challenger API")


@app.get("/")
def root():
    return {
        "message": "Champion/Challenger API active. Send requests to /predict or /feedback."
    }


@app.post("/predict", response_model=PredictResponse)
def predict(data: PredictRequest):
    model_used = choose_model()
    prediction, probability = run_prediction(data, model_used)

    request_id, timestamp = log_prediction(
        model_used=model_used,
        input_features=data.model_dump(),
        prediction=prediction,
        probability=probability,
    )

    return {
        "request_id": request_id,
        "prediction": prediction,
        "probability": probability,
        "model_used": model_used,
        "timestamp": timestamp,
    }


@app.post("/feedback")
def feedback(data: FeedbackRequest):
    found = update_actual_outcome(data.request_id, data.actual_outcome)
    if not found:
        raise HTTPException(
            status_code=404, detail="request_id not found in log records"
        )
    return {"status": "updated", "request_id": data.request_id}