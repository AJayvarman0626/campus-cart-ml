from pydantic import BaseModel

class PredictRequest(BaseModel):
    semester: int
    regulation: int
    category: int

class PredictResponse(BaseModel):
    recommended_category: int
