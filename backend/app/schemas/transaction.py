
from datetime import datetime
from decimal import Decimal
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class TransactionCreate(BaseModel):
    symbol: str = Field(min_length=1, max_length=20)
    transaction_type: Literal["BUY", "SELL"]
    quantity: Decimal = Field(gt=0, max_digits=15, decimal_places=4)
    price: Decimal = Field(gt=0, max_digits=15, decimal_places=2)

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        return value.strip().upper()


class TransactionResponse(BaseModel):
    id: UUID
    symbol: str
    transaction_type: str
    quantity: Decimal
    price: Decimal
    total_amount: Decimal
    created_at: datetime

    model_config = {"from_attributes": True}
