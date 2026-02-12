import os
import shutil
from sqlalchemy.orm import Session

from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import TrainingSample


class TrainingDatasetBuilder:
    """
    Convierte training_samples (PostgreSQL)
    en un dataset por carpetas para TensorFlow
    """

    DATASET_ROOT = "retrain_dataset"

    @staticmethod
    def build_dataset(min_confidence: float = 0.7):
        db: Session = SessionLocal()

        try:
            samples = (
                db.query(TrainingSample)
                .filter(
                    TrainingSample.true_class.isnot(None),
                    TrainingSample.used_for_training == False,
                    TrainingSample.confidence >= min_confidence
                )
                .all()
            )

            if not samples:
                return {"status": "empty", "message": "No hay datos para reentrenar"}

            os.makedirs(TrainingDatasetBuilder.DATASET_ROOT, exist_ok=True)

            for sample in samples:
                class_dir = os.path.join(
                    TrainingDatasetBuilder.DATASET_ROOT,
                    sample.true_class
                )
                os.makedirs(class_dir, exist_ok=True)

                filename = os.path.basename(sample.image_path)
                dest_path = os.path.join(class_dir, filename)

                if os.path.exists(sample.image_path):
                    shutil.copy(sample.image_path, dest_path)

                    sample.used_for_training = True

            db.commit()

            return {
                "status": "ok",
                "samples_used": len(samples),
                "dataset_path": TrainingDatasetBuilder.DATASET_ROOT
            }

        finally:
            db.close()
