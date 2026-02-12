from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib
import os

# ===== DATASET SIMPLE =====
X = [
    "necesito un martillo",
    "martillo de metal",
    "martillo para clavos",
    "quiero un martillo fuerte",

    "necesito un destornillador",
    "destornillador de cruz",
    "destornillador plano",
    "herramienta para tornillos",

    "necesito una llave",
    "llave inglesa",
    "llave para tuercas",
    "ajustar pernos"
]

y = [
    "hammer", "hammer", "hammer", "hammer",
    "screwdriver", "screwdriver", "screwdriver", "screwdriver",
    "wrench", "wrench", "wrench", "wrench"
]

# ===== PIPELINE =====
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression())
])

model.fit(X, y)

# ===== SAVE =====
MODEL_DIR = os.path.join(os.path.dirname(__file__), "model")
os.makedirs(MODEL_DIR, exist_ok=True)

joblib.dump(model, os.path.join(MODEL_DIR, "text_intent.joblib"))

print("✅ Modelo de texto entrenado y guardado")
