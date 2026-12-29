
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.holding import HoldingResponse
from app.services.holding_service import get_user_holdings

router = APIRouter(
    prefix="/api/v1/portfolio/holdings",
    tags=["Portfolio Holdings"]
)


@router.get("/", response_model=list[HoldingResponse])
def view_holdings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_holdings(db, current_user.id)
