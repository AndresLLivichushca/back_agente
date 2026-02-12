import torch
from PIL import Image
from torchvision import transforms
from ferreteria_backend.core.logging_config import get_logger

logger = get_logger("ImageService")

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

class ImageService:

    @staticmethod
    async def image_to_tensor(image_file):
        if not image_file:
            logger.info("No se recibió imagen")
            return None

        logger.info("Procesando imagen → tensor")

        image = Image.open(image_file.file).convert("RGB")
        tensor = transform(image).unsqueeze(0)

        logger.info(f"Tensor generado: shape={tensor.shape}")
        return tensor
