from fastapi import FastAPI
from app.schema import PredictRequest, PredictResponse
from app.model import predict_category

app = FastAPI(title="Campus Cart ML Service")

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    result = predict_category(
        req.semester,
        req.regulation,
        req.category
    )
    return {"recommended_category": result}
