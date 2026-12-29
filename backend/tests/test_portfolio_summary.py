
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import MagicMock

from app.services.portfolio_summary_service import get_portfolio_summary


def test_portfolio_summary_after_buy_and_sell():
    portfolio = SimpleNamespace(
        id="test-portfolio-id",
        initial_balance=Decimal("100000.00")
    )

    transactions = [
        SimpleNamespace(
            symbol="RELIANCE",
            transaction_type="BUY",
            quantity=Decimal("2"),
            price=Decimal("1000.00"),
            total_amount=Decimal("2000.00")
        ),
        SimpleNamespace(
            symbol="RELIANCE",
            transaction_type="SELL",
            quantity=Decimal("1"),
            price=Decimal("1100.00"),
            total_amount=Decimal("1100.00")
        )
    ]

    holdings = [
        SimpleNamespace(
            symbol="RELIANCE",
            quantity=Decimal("1"),
            average_buy_price=Decimal("1000.00")
        )
    ]

    db = MagicMock()

    portfolio_query = MagicMock()
    portfolio_query.filter.return_value.first.return_value = portfolio

    transaction_query = MagicMock()
    transaction_query.filter.return_value.order_by.return_value.all.return_value = transactions

    holding_query = MagicMock()
    holding_query.filter.return_value.all.return_value = holdings

    db.query.side_effect = [
        portfolio_query,
        transaction_query,
        holding_query
    ]

    result = get_portfolio_summary(db, "test-user-id")

    assert result["available_cash"] == Decimal("99100.00")
    assert result["invested_cost"] == Decimal("1000.00")
    assert result["realised_profit_loss"] == Decimal("100.00")
    assert result["holdings_count"] == 1
    assert result["total_book_value"] == Decimal("100100.00")


def test_summary_when_user_has_no_portfolio():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None

    result = get_portfolio_summary(db, "test-user-id")

    assert result is None
