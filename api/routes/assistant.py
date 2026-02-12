from fastapi import APIRouter, UploadFile, File, Form
from typing import Optional
import uuid

from ferreteria_backend.services.assistant_service import AssistantService
from ferreteria_backend.domain.product_schemas import AssistantDraftResponse

router = APIRouter(prefix="/assistant", tags=["Assistant"])


@router.post("/analyze", response_model=AssistantDraftResponse)
async def analyze_request(
    text: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    video: Optional[UploadFile] = File(None),
    audio: Optional[UploadFile] = File(None),
    session_id: Optional[str] = Form(None),
):
    # Usamos una conversación persistente
    conversation_id = session_id or str(uuid.uuid4())

    service = AssistantService()

    draft_response = await service.analyze(
        conversation_id=conversation_id,
        text=text,
        image=image,
        video=video,
        audio=audio,
    )

    return draft_response
