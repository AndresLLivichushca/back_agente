import mlflow
import mlflow.keras
from ferreteria_backend.ml.training.trainer import Trainer

class TrainingService:

    @staticmethod
    def train():
        trainer = Trainer()
        result = trainer.train()
        return result
