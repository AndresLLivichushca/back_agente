import asyncio
import sys
import os

# Esto asegura que Python encuentre la carpeta 'database' aunque la llames desde dentro
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import engine, Base
# Importamos los modelos para que Base los reconozca y cree las tablas
from database.models.agente_models import Product, Dataset, MLModel, ClientRequest, InferenceLog, RefinedScript
from database.models.product_stock import ProductStock

async def init_models():
    print("🚀 Creando tablas en la base de datos...")
    async with engine.begin() as conn:
        # Esto borrará y creará todo (CUIDADO: solo para desarrollo inicial)
        # await conn.run_sync(Base.metadata.drop_all) 
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tablas creadas con éxito.")

if __name__ == "__main__":
    asyncio.run(init_models())