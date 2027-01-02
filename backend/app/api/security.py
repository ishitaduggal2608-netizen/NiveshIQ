
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User

from app.schemas.security import (
    MessageAnalysisRequest,
    MessageAnalysisResponse,
    URLAnalysisRequest,
    URLAnalysisResponse,
)

from app.services.scam_detection_service import analyse_message
from app.services.url_detection_service import analyse_url
from app.services.security_history_service import save_security_scan


router = APIRouter(
    prefix="/api/v1/security",
    tags=["Financial Cybersecurity"]
)


@router.post(
    "/analyse-message",
    response_model=MessageAnalysisResponse
)
def analyse_scam_message(
    request: MessageAnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = analyse_message(request.message)

        save_security_scan(
            db=db,
            user_id=current_user.id,
            scan_type="message",
            scanned_content=request.message,
            result=result
        )

        return result

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Message analysis failed."
        ) from error


@router.post(
    "/analyse-url",
    response_model=URLAnalysisResponse
)
def analyse_suspicious_url(
    request: URLAnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = analyse_url(request.url)

        save_security_scan(
            db=db,
            user_id=current_user.id,
            scan_type="url",
            scanned_content=request.url,
            result=result
        )

        return result

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=422,
            detail=str(error)
        ) from error

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="URL analysis failed."
        ) from error
