
from decimal import Decimal
from pydantic import BaseModel


class PortfolioSummaryResponse(BaseModel):
    initial_balance: Decimal
    available_cash: Decimal
    invested_cost: Decimal
    total_book_value: Decimal
    realised_profit_loss: Decimal
    holdings_count: int
