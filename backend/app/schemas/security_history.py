
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class SecurityScanResponse(BaseModel):
    id: UUID
    scan_type: str
    scanned_content: str
    prediction: str
    risk_level: str
    malicious_probability: float | None
    benign_probability: float | None
    reasons: list[str]
    recommendation: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SecurityScanHistoryResponse(BaseModel):
    total: int
    scans: list[SecurityScanResponse]
