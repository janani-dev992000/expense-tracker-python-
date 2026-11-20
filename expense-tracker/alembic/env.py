
# Configuration	Purpose
# settings.DATABASE_URL	Gets PostgreSQL URL from Pydantic Settings
# Base.metadata	Contains registered SQLAlchemy tables
# target_metadata	Gives Alembic the model metadata to compare
# compare_type=True	Detects column data-type changes
# async_engine_from_config()	Creates an asynchronous SQLAlchemy engine
# connection.run_sync()	Runs Alembic's synchronous migration operations through the async connection
# pool.NullPool	Avoids maintaining a separate connection pool for migrations
import expense_tracker.models
import asyncio

from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

from expense_tracker.core.config import settings
from expense_tracker.database.connection import Base
import expense_tracker.models  # Registers all models


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Load database URL from Pydantic Settings
config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL.replace("%", "%%")
)

# SQLAlchemy model metadata
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    url = settings.DATABASE_URL

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
