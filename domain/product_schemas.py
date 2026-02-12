from pydantic import BaseModel
from typing import List, Optional


# ✅ Schema ÚNICO y correcto para productos
class ProductResponse(BaseModel):
    product_code: str
    brand: str
    model: str
    image_path: Optional[str] = None
    confidence: Optional[float] = None  # 🔥 CLAVE
    source: str


class AssistantDraftResponse(BaseModel):
    conversation_id: str
    intent: str
    refined_text: str
    products: List[ProductResponse]
