import asyncio

from ferreteria_backend.database.connection import engine
from ferreteria_backend.database.base import Base
from ferreteria_backend.database import models  # 👈 IMPORTANTE: registra las tablas


async def create_tables():
    print("🚀 Creando tablas (async)...")

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("✅ Tablas creadas correctamente")


if __name__ == "__main__":
    asyncio.run(create_tables())
