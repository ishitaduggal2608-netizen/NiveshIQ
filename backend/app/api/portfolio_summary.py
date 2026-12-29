
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.portfolio_summary import PortfolioSummaryResponse
from app.services.portfolio_summary_service import get_portfolio_summary

router = APIRouter(
    prefix="/api/v1/portfolio",
    tags=["Portfolio Summary"]
)


@router.get(
    "/summary",
    response_model=PortfolioSummaryResponse
)
def view_portfolio_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    summary = get_portfolio_summary(db, current_user.id)

    if summary is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No virtual portfolio found. Create one first."
        )

    return summary
