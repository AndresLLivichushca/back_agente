from fastapi import APIRouter
from pydantic import BaseModel
from ferreteria_backend.ml.nlp.text_classifier import classify_text

router = APIRouter(prefix="/text", tags=["Text"])

class TextInput(BaseModel):
    text: str

@router.post("/classify")
def classify(data: TextInput):
    intent = classify_text(data.text)
    return {
        "intent": intent
    }
