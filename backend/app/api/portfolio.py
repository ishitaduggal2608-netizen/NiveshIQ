from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.portfolio import PortfolioCreate, PortfolioResponse
from app.services.portfolio_service import (
    create_user_portfolio,
    get_user_portfolio
)


router = APIRouter(
    prefix="/api/v1/portfolio",
    tags=["Virtual Portfolio"]
)


@router.post(
    "/",
    response_model=PortfolioResponse,
    status_code=status.HTTP_201_CREATED
)
def create_portfolio(
    portfolio_data: PortfolioCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    portfolio = create_user_portfolio(
        db,
        current_user.id,
        portfolio_data.name
    )

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already have a virtual portfolio."
        )

    return portfolio


@router.get(
    "/",
    response_model=PortfolioResponse
)
def view_portfolio(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    portfolio = get_user_portfolio(db, current_user.id)

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No virtual portfolio found. Create one first."
        )

    return portfolio