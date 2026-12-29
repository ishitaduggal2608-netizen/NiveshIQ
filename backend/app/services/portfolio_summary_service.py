
from decimal import Decimal
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.models.holding import Holding


ZERO = Decimal("0.00")


def get_portfolio_summary(db: Session, user_id: UUID):
    portfolio = (
        db.query(Portfolio)
        .filter(Portfolio.user_id == user_id)
        .first()
    )

    if not portfolio:
        return None

    transactions = (
        db.query(Transaction)
        .filter(Transaction.portfolio_id == portfolio.id)
        .order_by(Transaction.created_at.asc(), Transaction.id.asc())
        .all()
    )

    holdings = (
        db.query(Holding)
        .filter(Holding.portfolio_id == portfolio.id)
        .all()
    )

    available_cash = portfolio.initial_balance
    realised_profit_loss = ZERO

    # Track weighted-average cost for each symbol.
    positions = {}

    for transaction in transactions:
        symbol = transaction.symbol

        if symbol not in positions:
            positions[symbol] = {
                "quantity": Decimal("0"),
                "average_cost": Decimal("0")
            }

        position = positions[symbol]
        quantity = transaction.quantity
        price = transaction.price
        amount = transaction.total_amount

        if transaction.transaction_type == "BUY":
            old_quantity = position["quantity"]
            new_quantity = old_quantity + quantity

            old_cost = old_quantity * position["average_cost"]
            new_cost = old_cost + amount

            position["quantity"] = new_quantity
            position["average_cost"] = new_cost / new_quantity

            available_cash -= amount

        elif transaction.transaction_type == "SELL":
            realised_profit_loss += (
                price - position["average_cost"]
            ) * quantity

            position["quantity"] -= quantity
            available_cash += amount

    invested_cost = sum(
        (
            holding.quantity * holding.average_buy_price
            for holding in holdings
        ),
        ZERO
    )

    total_book_value = available_cash + invested_cost

    return {
        "initial_balance": portfolio.initial_balance,
        "available_cash": available_cash.quantize(Decimal("0.01")),
        "invested_cost": invested_cost.quantize(Decimal("0.01")),
        "total_book_value": total_book_value.quantize(Decimal("0.01")),
        "realised_profit_loss": realised_profit_loss.quantize(Decimal("0.01")),
        "holdings_count": len(holdings)
    }
