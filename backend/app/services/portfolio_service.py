from decimal import Decimal
from sqlalchemy.orm import Session

from app.models.portfolio import Portfolio


def create_user_portfolio(
    db: Session,
    user_id,
    name: str = "My Virtual Portfolio"
):
    existing_portfolio = db.query(Portfolio).filter(
        Portfolio.user_id == user_id
    ).first()

    if existing_portfolio:
        return None

    portfolio = Portfolio(
        user_id=user_id,
        name=name,
        initial_balance=Decimal("100000.00")
    )

    db.add(portfolio)
    db.commit()
    db.refresh(portfolio)

    return portfolio


def get_user_portfolio(db: Session, user_id):
    return db.query(Portfolio).filter(
        Portfolio.user_id == user_id
    ).first()