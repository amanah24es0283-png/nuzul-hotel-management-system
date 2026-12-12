import uuid
from sqlalchemy import String, Uuid, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Guest(Base):
    __tablename__ = "guests"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    full_name: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str | None] = mapped_column(String(255), unique=True)
    phone: Mapped[str] = mapped_column(String(30), nullable=False)
    nationality: Mapped[str | None] = mapped_column(String(80))
    identity_number: Mapped[str | None] = mapped_column(String(100), unique=True)
    address: Mapped[str | None] = mapped_column(Text)
