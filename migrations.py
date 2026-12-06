"""Apply Alembic migrations when the app starts."""

from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import inspect

from database import engine

ALEMBIC_INI = Path(__file__).resolve().parent / "alembic.ini"

# First migration: creates the users and items tables exactly as the app's old
# create_all() did. Databases created before Alembic was set up are stamped at it.
BASELINE_REVISION = "1afd6452e1b2"


def run_migrations() -> None:
    """Bring the database schema up to the latest migration (alembic upgrade head)."""
    config = Config(str(ALEMBIC_INI))

    tables = set(inspect(engine).get_table_names())
    if "alembic_version" not in tables and {"users", "items"} <= tables:
        # Tables were made by create_all() before migrations existed: record them as
        # the baseline instead of trying (and failing) to create them again.
        print("Existing tables found without migration history; marking as baseline.")
        command.stamp(config, BASELINE_REVISION)

    command.upgrade(config, "head")
