from logging.config import fileConfig
from sqlalchemy import create_engine, pool
from alembic import context
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from config import get_settings
from database import Base
import models  # Import all models

# this is the Alembic Config object
config = context.config

# Database URL from config.py / .env. It's passed straight to SQLAlchemy rather than
# stored with config.set_main_option(): the password is URL-encoded and may contain
# "%", which Alembic's configparser would treat as interpolation syntax and reject.
database_url = get_settings().DATABASE_URL

# Interpret the config file for Python logging
if config.config_file_name is not None:
    # Keep other loggers (e.g. uvicorn's) working when migrations run at app startup
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = create_engine(database_url, poolclass=pool.NullPool)

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
