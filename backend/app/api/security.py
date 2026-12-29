
from fastapi import APIRouter, HTTPException

from app.schemas.security import (
    MessageAnalysisRequest,
    MessageAnalysisResponse
)
from app.services.scam_detection_service import analyse_message

router = APIRouter(
    prefix="/api/v1/security",
    tags=["Financial Cybersecurity"]
)


@router.post(
    "/analyse-message",
    response_model=MessageAnalysisResponse
)
def analyse_scam_message(
    request: MessageAnalysisRequest
):
    try:
        return analyse_message(request.message)
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Message analysis failed."
        ) from error
