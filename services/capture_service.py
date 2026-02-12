from ferreteria_backend.core.logging_config import get_logger
from ferreteria_backend.services.image_service import ImageService
from ferreteria_backend.services.audio_service import AudioService

logger = get_logger("CaptureService")


class CaptureService:

    @staticmethod
    async def process(text, image, audio):
        logger.info("=== NUEVA CAPTURA ===")
        logger.info(f"Texto recibido: {text}")

        # =========================
        # 🖼️ IMAGEN
        # =========================
        image_tensor = None
        if image:
            image_tensor = await ImageService.image_to_tensor(image)
            logger.info("Imagen procesada → tensor generado")
        else:
            logger.info("No se recibió imagen")

        # =========================
        # 🎤 AUDIO
        # =========================
        audio_text = None
        if audio:
            audio_text = await AudioService.transcribe(audio)
            logger.info(f"Audio transcrito: {audio_text}")
        else:
            logger.info("No se recibió audio")

        # =========================
        # 🧠 TEXTO FINAL COMBINADO
        # =========================
        combined_text = text or ""
        if audio_text:
            combined_text = f"{combined_text} {audio_text}".strip()

        logger.info("📦 Resumen captura:")
        logger.info(f"Texto final: {combined_text}")
        logger.info(f"Imagen: {image is not None}")
        logger.info(f"Audio: {audio is not None}")
        
        return {
            "text": combined_text,
            "image_tensor": image_tensor,
            "has_image": image_tensor is not None,
            "has_audio": audio_text is not None
        }
