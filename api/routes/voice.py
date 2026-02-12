from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import uuid
import shutil

from ferreteria_backend.ml.stt.speech_to_text import transcribe_audio

router = APIRouter(prefix="/voice", tags=["Voice"])

TEMP_DIR = os.path.abspath("temp_audio")
os.makedirs(TEMP_DIR, exist_ok=True)


@router.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    if not file.content_type.startswith("audio/"):
        raise HTTPException(
            status_code=400,
            detail="El archivo enviado no es audio"
        )

    filename = f"{uuid.uuid4()}.input"
    audio_path = os.path.join(TEMP_DIR, filename)

    try:
        with open(audio_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = transcribe_audio(audio_path)
        return {"transcription": text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(audio_path):
            try:
                os.remove(audio_path)
            except PermissionError:
                pass
