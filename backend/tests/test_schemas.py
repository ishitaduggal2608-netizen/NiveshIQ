
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.transaction import TransactionCreate


def test_valid_buy_transaction():
    transaction = TransactionCreate(
        symbol="reliance",
        transaction_type="BUY",
        quantity="2",
        price="1000"
    )

    assert transaction.symbol == "RELIANCE"
    assert transaction.transaction_type == "BUY"
    assert transaction.quantity == Decimal("2")
    assert transaction.price == Decimal("1000")


def test_valid_sell_transaction():
    transaction = TransactionCreate(
        symbol="TCS",
        transaction_type="SELL",
        quantity="1",
        price="3500"
    )

    assert transaction.transaction_type == "SELL"


def test_invalid_transaction_type():
    with pytest.raises(ValidationError):
        TransactionCreate(
            symbol="RELIANCE",
            transaction_type="HOLD",
            quantity="2",
            price="1000"
        )


def test_zero_quantity_rejected():
    with pytest.raises(ValidationError):
        TransactionCreate(
            symbol="RELIANCE",
            transaction_type="BUY",
            quantity="0",
            price="1000"
        )


def test_negative_price_rejected():
    with pytest.raises(ValidationError):
        TransactionCreate(
            symbol="RELIANCE",
            transaction_type="BUY",
            quantity="2",
            price="-100"
        )
