import os
import tempfile

from ferreteria_backend.ml.inference.predictor import predict_image
from ferreteria_backend.ml.vision.video_predictor import predict_video
from ferreteria_backend.services.training_service import TrainingDataService


class VisionService:

    @staticmethod
    def analyze_image(image_bytes: bytes):
        result = predict_image(image_bytes)

        predicted_class = result.get("class")
        confidence = result.get("confidence", 0.0)

        # Aprendizaje continuo (imagen)
        if predicted_class and confidence >= 0.5:
            TrainingDataService.save_sample(
                image_path="inference_upload",
                predicted_class=predicted_class,
                confidence=confidence
            )

        return result

    @staticmethod
    def analyze_video(video_bytes: bytes):
        # Guardar video temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
            tmp.write(video_bytes)
            video_path = tmp.name

        try:
            result = predict_video(video_path)
            return result
        finally:
            if os.path.exists(video_path):
                os.remove(video_path)
