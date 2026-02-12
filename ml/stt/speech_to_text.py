import whisper
import tempfile
import os
import wave
from fastapi import UploadFile

# Cargar modelo UNA SOLA VEZ
model = whisper.load_model("base")


def _get_audio_duration(path: str) -> float:
    with wave.open(path, "rb") as audio:
        frames = audio.getnframes()
        rate = audio.getframerate()
        return frames / float(rate)


async def transcribe_audio(file: UploadFile) -> tuple[str, float]:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(await file.read())
        audio_path = tmp.name

    try:
        result = model.transcribe(audio_path, language="es")
        transcription = result["text"].strip()
        duration = _get_audio_duration(audio_path)

        return transcription, duration

    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)
