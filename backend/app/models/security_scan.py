
import uuid

from sqlalchemy import (
    Column,
    String,
    DateTime,
    ForeignKey,
    JSON,
    Text,
    Numeric,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class SecurityScan(Base):
    __tablename__ = "security_scans"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    scan_type = Column(String(20), nullable=False)
    scanned_content = Column(Text, nullable=False)

    prediction = Column(String(50), nullable=False)
    risk_level = Column(String(20), nullable=False)

    malicious_probability = Column(Numeric(6, 5), nullable=True)
    benign_probability = Column(Numeric(6, 5), nullable=True)

    reasons = Column(JSON, nullable=False, default=list)
    recommendation = Column(Text, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
