import uuid
from decimal import Decimal
from sqlalchemy import Uuid, ForeignKey, Numeric, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class ReservationRoom(Base):
    __tablename__ = "reservation_rooms"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    reservation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("reservations.id"), nullable=False
    )
    room_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("rooms.id"), nullable=False
    )
    nightly_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    guests_count: Mapped[int] = mapped_column(Integer, nullable=False)
