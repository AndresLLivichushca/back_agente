import asyncio
from ferreteria_backend.database.session import AsyncSessionLocal
from ferreteria_backend.database.models.agente_models import MLModel

MODEL_PATH = "ferreteria_backend/ml/models/checkpoints/cnn_sneakers.pt"

async def register_model():
    async with AsyncSessionLocal() as db:
        model = MLModel(
            model_name="cnn_sneakers",
            model_version="v1",
            dataset_id=1,          # ajusta si luego usas otro dataset
            model_path=MODEL_PATH,
            accuracy=0.5054        # usa la última Val Acc que viste
        )
        db.add(model)
        await db.commit()

        print("✅ Modelo registrado en BD")

if __name__ == "__main__":
    asyncio.run(register_model())
