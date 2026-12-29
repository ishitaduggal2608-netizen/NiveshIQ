
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class HoldingResponse(BaseModel):
    id: UUID
    symbol: str
    quantity: Decimal
    average_buy_price: Decimal
    updated_at: datetime

    model_config = {"from_attributes": True}
