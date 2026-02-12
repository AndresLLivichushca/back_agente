import joblib
import os

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "model",
    "text_intent.joblib"
)

model = joblib.load(MODEL_PATH)

def classify_text(text: str) -> str:
    prediction = model.predict([text])[0]
    print("🧠 NLP intent:", prediction, "| text:", text)
    return prediction
