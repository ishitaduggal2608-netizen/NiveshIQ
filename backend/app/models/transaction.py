import uuid

from sqlalchemy import (
    Column,
    String,
    DateTime,
    Numeric,
    ForeignKey,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class Transaction(Base):
    __tablename__ = "transactions"

    __table_args__ = (
        CheckConstraint(
            "transaction_type IN ('BUY', 'SELL')",
            name="valid_transaction_type"
        ),
        CheckConstraint(
            "quantity > 0",
            name="positive_transaction_quantity"
        ),
        CheckConstraint(
            "price > 0",
            name="positive_transaction_price"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    portfolio_id = Column(
        UUID(as_uuid=True),
        ForeignKey("portfolios.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    symbol = Column(
        String(20),
        nullable=False,
        index=True
    )

    transaction_type = Column(
        String(10),
        nullable=False
    )

    quantity = Column(
        Numeric(15, 4),
        nullable=False
    )

    price = Column(
        Numeric(15, 2),
        nullable=False
    )

    total_amount = Column(
        Numeric(15, 2),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )