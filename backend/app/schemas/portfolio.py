
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field


class PortfolioCreate(BaseModel):
    name: str = Field(
        default="My Virtual Portfolio",
        min_length=2,
        max_length=100
    )


class PortfolioResponse(BaseModel):
    id: UUID
    name: str
    initial_balance: Decimal
    created_at: datetime

    model_config = {"from_attributes": True}
