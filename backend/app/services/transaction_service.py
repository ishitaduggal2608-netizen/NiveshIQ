
from decimal import Decimal
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.models.holding import Holding


def get_available_cash(db: Session, portfolio: Portfolio) -> Decimal:
    transactions = (
        db.query(Transaction)
        .filter(Transaction.portfolio_id == portfolio.id)
        .all()
    )

    cash = portfolio.initial_balance

    for transaction in transactions:
        if transaction.transaction_type == "BUY":
            cash -= transaction.total_amount
        else:
            cash += transaction.total_amount

    return cash


def execute_trade(
    db: Session,
    user_id: UUID,
    symbol: str,
    transaction_type: str,
    quantity: Decimal,
    price: Decimal,
):
    symbol = symbol.strip().upper()
    total_amount = (quantity * price).quantize(Decimal("0.01"))

    try:
        portfolio = (
            db.query(Portfolio)
            .filter(Portfolio.user_id == user_id)
            .with_for_update()
            .first()
        )

        if not portfolio:
            raise HTTPException(
                status_code=404,
                detail="Create a virtual portfolio first."
            )

        holding = (
            db.query(Holding)
            .filter(
                Holding.portfolio_id == portfolio.id,
                Holding.symbol == symbol
            )
            .with_for_update()
            .first()
        )

        cash = get_available_cash(db, portfolio)

        if transaction_type == "BUY":
            if cash < total_amount:
                raise HTTPException(
                    status_code=400,
                    detail="Insufficient virtual cash balance."
                )

            if holding:
                old_quantity = holding.quantity
                new_quantity = old_quantity + quantity

                old_cost = old_quantity * holding.average_buy_price
                new_cost = old_cost + total_amount

                holding.quantity = new_quantity
                holding.average_buy_price = (
                    new_cost / new_quantity
                ).quantize(Decimal("0.01"))
            else:
                holding = Holding(
                    portfolio_id=portfolio.id,
                    symbol=symbol,
                    quantity=quantity,
                    average_buy_price=price
                )
                db.add(holding)

        elif transaction_type == "SELL":
            if not holding or holding.quantity < quantity:
                raise HTTPException(
                    status_code=400,
                    detail="You do not own enough units to sell."
                )

            holding.quantity -= quantity

            if holding.quantity == 0:
                db.delete(holding)

        else:
            raise HTTPException(
                status_code=400,
                detail="Transaction type must be BUY or SELL."
            )

        transaction = Transaction(
            portfolio_id=portfolio.id,
            symbol=symbol,
            transaction_type=transaction_type,
            quantity=quantity,
            price=price,
            total_amount=total_amount
        )

        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    except HTTPException:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise
