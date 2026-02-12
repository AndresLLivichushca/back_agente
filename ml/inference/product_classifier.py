import tensorflow as tf
import numpy as np
import cv2
import os

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "../models/products_classifier.h5"
)

CLASS_NAMES = [
    "audifonos",
    "destornillador",
    "laptop",
    "martillo",
    "mouse",
    "parlante"
]

model = tf.keras.models.load_model(MODEL_PATH)

def predict_product(image_path: str):
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    preds = model.predict(img)
    idx = int(np.argmax(preds))

    return {
        "label": CLASS_NAMES[idx],
        "confidence": float(np.max(preds))
    }
