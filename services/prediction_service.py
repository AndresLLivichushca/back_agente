from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import Prediction


def save_prediction(result: dict):
    db = SessionLocal()
    try:
        prediction = Prediction(
            class_index=result["class_index"],
            class_name=result["class_name"],
            confidence=result["confidence"],
            probabilities=result["probabilities"],
        )
        db.add(prediction)
        db.commit()
    finally:
        db.close()
