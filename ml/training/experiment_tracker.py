import mlflow
import mlflow.tensorflow
from pathlib import Path
from typing import Dict, Any


class ExperimentTracker:
    def __init__(
        self,
        experiment_name: str = "ferreteria-image-classifier",
        tracking_uri: str = "file:./mlruns",
    ):
        """
        MLflow Experiment Tracker
        """
        mlflow.set_tracking_uri(tracking_uri)
        mlflow.set_experiment(experiment_name)
        self.experiment_name = experiment_name

    def start_run(self, run_name: str = None):
        """
        Inicia un run de MLflow
        """
        return mlflow.start_run(run_name=run_name)

    def log_params(self, params: Dict[str, Any]):
        """
        Registra hiperparámetros
        """
        for key, value in params.items():
            mlflow.log_param(key, value)

    def log_metrics(self, metrics: Dict[str, float]):
        """
        Registra métricas
        """
        for key, value in metrics.items():
            mlflow.log_metric(key, value)

    def log_artifacts(self, artifacts_path: str):
        """
        Registra artefactos (plots, json, etc.)
        """
        path = Path(artifacts_path)
        if path.exists():
            mlflow.log_artifacts(str(path))

    def log_model(self, model, artifact_path: str = "model"):
        """
        Guarda el modelo TensorFlow (.h5)
        """
        mlflow.tensorflow.log_model(
            tf_saved_model_dir=model,
            artifact_path=artifact_path
        )

    def register_model(
        self,
        run_id: str,
        model_name: str,
        artifact_path: str = "model",
        stage: str = "Staging",
    ):
        """
        Registra el modelo en MLflow Model Registry
        """
        model_uri = f"runs:/{run_id}/{artifact_path}"

        registered_model = mlflow.register_model(
            model_uri=model_uri,
            name=model_name,
        )

        client = mlflow.tracking.MlflowClient()
        client.transition_model_version_stage(
            name=model_name,
            version=registered_model.version,
            stage=stage,
            archive_existing_versions=True,
        )

        return registered_model
