from fastapi import APIRouter, UploadFile, File, Form
from typing import Optional
from ferreteria_backend.services.capture_service import CaptureService

router = APIRouter(prefix="/capture", tags=["Capture"])

@router.post("")
async def capture(
    text: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    audio: Optional[UploadFile] = File(None),
):
    return await CaptureService.process(text, image, audio)
