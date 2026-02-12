import tensorflow as tf
import numpy as np

class InferenceService:

    def __init__(self, model_path: str, class_names: list):
        self.model = tf.keras.models.load_model(model_path)
        self.class_names = class_names

    def predict(self, img_array):
        preds = self.model.predict(img_array)
        idx = int(np.argmax(preds))
        return {
            "class": self.class_names[idx],
            "confidence": float(preds[0][idx])
        }
