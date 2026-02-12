from sqlalchemy.orm import Session
from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import InferenceLog

class InferenceRepository:

    @staticmethod
    def save(request_id, brand, model, confidence, model_used):
        db: Session = SessionLocal()
        try:
            log = InferenceLog(
                request_id=request_id,
                predicted_brand=brand,
                predicted_model=model,
                confidence=confidence,
                model_used=model_used
            )
            db.add(log)
            db.commit()
        finally:
            db.close()
