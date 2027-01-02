
from typing import Literal

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.security_history import SecurityScanHistoryResponse
from app.services.security_history_service import get_security_scan_history


router = APIRouter(
    prefix="/api/v1/security/history",
    tags=["Security Scan History"]
)


@router.get("", response_model=SecurityScanHistoryResponse)
def read_security_scan_history(
    scan_type: Literal["message", "url"] | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_security_scan_history(
        db=db,
        user_id=current_user.id,
        scan_type=scan_type,
        skip=skip,
        limit=limit
    )
