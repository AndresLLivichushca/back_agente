import cv2
import numpy as np
import tensorflow as tf
from collections import Counter

MODEL_PATH = "ferreteria_backend/ml/models/products_classifier.h5"

CLASS_NAMES = [
    "audifonos",
    "destornillador",
    "laptop",
    "martillo",
    "mouse",
    "parlante"
]

# Cargar modelo UNA SOLA VEZ
model = tf.keras.models.load_model(MODEL_PATH)


def predict_video(video_path: str, frame_step: int = 10):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("No se pudo abrir el video")

    predictions = []
    confidences = []

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % frame_step == 0:
            frame_resized = cv2.resize(frame, (224, 224))
            frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)

            img_array = frame_rgb / 255.0
            img_array = np.expand_dims(img_array, axis=0)

            preds = model.predict(img_array, verbose=0)[0]
            idx = int(np.argmax(preds))

            predictions.append(CLASS_NAMES[idx])
            confidences.append(float(preds[idx]))

        frame_count += 1

    cap.release()

    if not predictions:
        return {
            "class": None,
            "confidence": 0.0,
            "frames_analyzed": 0
        }

    # Votación mayoritaria
    final_class = Counter(predictions).most_common(1)[0][0]
    avg_confidence = float(np.mean(confidences))

    return {
        "class": final_class,
        "confidence": avg_confidence,
        "frames_analyzed": len(predictions)
    }
