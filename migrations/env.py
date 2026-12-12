from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from app.core.database import Base
from app.models.entities import Tenant, Hotel, Branch
from app.models.users import User, Role, UserRole
from app.models.rooms import RoomType, Room, MeetingHall
from app.models.guests import Guest
from app.models.reservations import Reservation
from app.models.reservation_rooms import ReservationRoom
from app.models.payments import Payment
from app.models.invoices import Invoice
from app.models.invoice_items import InvoiceItem
from app.models.meeting_reservations import MeetingReservation
from app.models.housekeeping import HousekeepingTask
from dotenv import load_dotenv
import os

load_dotenv()
config = context.config

if config.config_file_name:
    fileConfig(config.config_file_name)

config.set_main_option(
    "sqlalchemy.url",
    os.getenv("DATABASE_URL", "postgresql+psycopg:///nuzul_db")
)

from app.models.audit_logs import AuditLog
target_metadata = Base.metadata

def run_migrations_offline():
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
