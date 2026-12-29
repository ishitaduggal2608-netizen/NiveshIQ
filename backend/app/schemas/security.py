
from pydantic import BaseModel, Field


class MessageAnalysisRequest(BaseModel):
    message: str = Field(
        min_length=3,
        max_length=5000
    )


class MessageAnalysisResponse(BaseModel):
    prediction: str
    risk_level: str
    spam_probability: float
    ham_probability: float
    reasons: list[str]
    recommendation: str
