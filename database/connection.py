from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import declarative_base
import os

DATABASE_URL = os.getenv(
    "PG_URL",
    "postgresql+asyncpg://postgres:jose12345@localhost:5432/agente_dataset"
)

engine = create_async_engine(
    DATABASE_URL,
    echo=True
)

Base = declarative_base()
