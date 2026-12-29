
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest


@pytest.fixture
def sample_portfolio():
    return SimpleNamespace(
        id="test-portfolio-id",
        initial_balance=Decimal("100000.00")
    )


@pytest.fixture
def mock_db(sample_portfolio):
    db = MagicMock()

    portfolio_query = MagicMock()
    portfolio_query.filter.return_value.first.return_value = sample_portfolio

    transaction_query = MagicMock()
    transaction_query.filter.return_value.order_by.return_value.all.return_value = []

    holding_query = MagicMock()
    holding_query.filter.return_value.all.return_value = []

    db.query.side_effect = [
        portfolio_query,
        transaction_query,
        holding_query
    ]

    return db
