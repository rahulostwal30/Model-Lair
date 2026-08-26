from typing import List, Union
from pydantic import BaseModel


class PredictRequest(BaseModel):
    Age: float
    EstimatedSalary: float


class PredictResponse(BaseModel):
    request_id: str
    prediction: Union[int, str]
    probability: Union[float, List[float]]
    model_used: str
    timestamp: str


class FeedbackRequest(BaseModel):
    request_id: str
    actual_outcome: Union[int, str]