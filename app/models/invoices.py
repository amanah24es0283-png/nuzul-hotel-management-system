import uuid
from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Uuid, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    reservation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("reservations.id"), nullable=False
    )
    invoice_number: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )
    subtotal: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    tax_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), default=Decimal("0.00"), nullable=False
    )
    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    currency: Mapped[str] = mapped_column(
        String(3), default="IQD", nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(30), default="unpaid", nullable=False
    )
    issued_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )
    due_at: Mapped[datetime | None] = mapped_column(DateTime)
