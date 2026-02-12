from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import TrainingSample


class TrainingDataService:

    @staticmethod
    def save_sample(
        image_path: str,
        predicted_class: str,
        confidence: float
    ):
        db = SessionLocal()
        try:
            sample = TrainingSample(
                image_path=image_path,
                predicted_class=predicted_class,
                confidence=confidence
            )
            db.add(sample)
            db.commit()
        finally:
            db.close()

    @staticmethod
    def confirm_label(sample_id: int, true_class: str):
        db = SessionLocal()
        try:
            sample = db.query(TrainingSample).filter(
                TrainingSample.id == sample_id
            ).first()

            if sample:
                sample.true_class = true_class
                db.commit()
        finally:
            db.close()
