import uuid
from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Uuid, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    reservation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("reservations.id"), nullable=False
    )
    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    currency: Mapped[str] = mapped_column(
        String(3), default="IQD", nullable=False
    )
    payment_method: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(20), default="pending", nullable=False
    )
    transaction_reference: Mapped[str | None] = mapped_column(String(150))
    paid_at: Mapped[datetime | None] = mapped_column(DateTime)
