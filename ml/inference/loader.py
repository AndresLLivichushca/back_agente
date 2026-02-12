import torch
from sqlalchemy import select
from ferreteria_backend.database.session import AsyncSessionLocal
from ferreteria_backend.database.models.agente_models import MLModel
from ferreteria_backend.ml.models.cnn import build_model

CLASSES = [
    "adidas_samba",
    "nike_air_force_1_low",
    "puma_suede_classic",
    "vans_old_skool"
]

device = "cuda" if torch.cuda.is_available() else "cpu"


async def load_latest_model():
    async with AsyncSessionLocal() as db:
        result = await db.execute(
            select(MLModel).order_by(MLModel.created_at.desc())
        )
        model_record = result.scalars().first()

        if not model_record:
            raise Exception("❌ No hay modelos registrados en BD")

        checkpoint = torch.load(
            model_record.model_path,
            map_location=device
        )

        model = build_model(num_classes=len(checkpoint["classes"]))
        model.load_state_dict(checkpoint["state_dict"])
        model.to(device)
        model.eval()

        return model, model_record
