
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.portfolio import Portfolio
from app.models.holding import Holding


def get_user_holdings(db: Session, user_id: UUID):
    portfolio = (
        db.query(Portfolio)
        .filter(Portfolio.user_id == user_id)
        .first()
    )

    if not portfolio:
        return []

    return (
        db.query(Holding)
        .filter(Holding.portfolio_id == portfolio.id)
        .order_by(Holding.symbol.asc())
        .all()
    )
