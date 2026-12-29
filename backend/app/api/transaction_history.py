
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.transaction import TransactionResponse
from app.services.transaction_history_service import get_user_transactions

router = APIRouter(
    prefix="/api/v1/portfolio/transactions",
    tags=["Transaction History"]
)


@router.get("/history", response_model=list[TransactionResponse])
def view_transaction_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_transactions(db, current_user.id)
