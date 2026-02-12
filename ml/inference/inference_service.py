import torch
from PIL import Image
import numpy as np

from ml.inference.loader import load_latest_model
from ml.data.transforms import val_transforms

CLASSES = [
    "adidas_samba",
    "nike_air_force_1_low",
    "puma_suede_classic",
    "vans_old_skool"
]

device = "cuda" if torch.cuda.is_available() else "cpu"


async def run_inference(image_path: str):
    """
    Ejecuta inferencia sobre una imagen y retorna
    clase detectada + confianza
    """

    # 1️⃣ Cargar modelo desde BD
    model, model_record = await load_latest_model()

    # 2️⃣ Cargar imagen
    image = Image.open(image_path).convert("RGB")
    image = val_transforms(image)
    image = image.unsqueeze(0).to(device)

    # 3️⃣ Inferencia
    with torch.no_grad():
        outputs = model(image)
        probs = torch.softmax(outputs, dim=1)
        confidence, predicted_class = torch.max(probs, dim=1)

    class_idx = predicted_class.item()
    confidence = confidence.item()

    return {
        "class_index": class_idx,
        "class_name": CLASSES[class_idx],
        "confidence": round(confidence, 4),
        "model_version": model_record.model_version,
        "model_id": model_record.id
    }
