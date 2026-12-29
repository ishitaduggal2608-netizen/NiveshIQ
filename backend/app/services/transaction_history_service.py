
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.portfolio import Portfolio
from app.models.transaction import Transaction


def get_user_transactions(db: Session, user_id: UUID):
    portfolio = (
        db.query(Portfolio)
        .filter(Portfolio.user_id == user_id)
        .first()
    )

    if not portfolio:
        return []

    return (
        db.query(Transaction)
        .filter(Transaction.portfolio_id == portfolio.id)
        .order_by(Transaction.created_at.desc())
        .all()
    )
