import shutil
from pathlib import Path
from ferreteria_backend.database.session import get_db
from ferreteria_backend.database.models import TrainingSample

BASE_DATASET = Path("ml/datasets/retraining")

class DatasetBuilder:

    @staticmethod
    def build():
        db = next(get_db())

        samples = db.query(TrainingSample)\
            .filter(
                TrainingSample.true_class.isnot(None),
                TrainingSample.used_for_training == False
            ).all()

        for s in samples:
            class_dir = BASE_DATASET / s.true_class
            class_dir.mkdir(parents=True, exist_ok=True)

            shutil.copy(s.image_path, class_dir)

            s.used_for_training = True

        db.commit()

        return len(samples)
