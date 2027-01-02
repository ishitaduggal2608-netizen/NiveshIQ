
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


from pydantic import BaseModel, Field, field_validator


class URLAnalysisRequest(BaseModel):
    url: str = Field(..., min_length=8, max_length=2048)

    @field_validator("url")
    @classmethod
    def validate_url(cls, value):
        value = value.strip()

        if not value.startswith(("http://", "https://")):
            raise ValueError("URL must start with http:// or https://")

        from urllib.parse import urlparse

        parsed = urlparse(value)

        if not parsed.hostname:
            raise ValueError("URL must contain a valid hostname.")

        return value


class URLAnalysisResponse(BaseModel):
    url: str
    prediction: str
    risk_level: str
    malicious_probability: float
    benign_probability: float
    reasons: list[str]
    recommendation: str
