from fastapi import UploadFile
from ferreteria_backend.ml.stt.speech_to_text import transcribe_audio
from ferreteria_backend.core.logging_config import get_logger

logger = get_logger("AudioService")


class AudioService:

    @staticmethod
    async def transcribe(audio: UploadFile) -> str | None:
        """
        Transcribe audio usando Whisper
        """
        if not audio:
            return None

        try:
            logger.info("🎤 Iniciando transcripción de audio")
            text, duration = await transcribe_audio(audio)
            logger.info(f"📝 Audio transcrito ({duration:.2f}s): {text}")
            return text

        except Exception as e:
            logger.error(f"❌ Error transcribiendo audio: {e}")
            return None
