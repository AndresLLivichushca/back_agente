# =========================
# 1. ENV
# =========================
from dotenv import load_dotenv
load_dotenv()

import os
import uuid

# =========================
# 2. IMPORTS
# =========================
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from ferreteria_backend.api.routes.assistant import router as assistant_router
from ferreteria_backend.services.model_training_service import TrainingService
from ferreteria_backend.services.dataset_builder import TrainingDatasetBuilder
from ferreteria_backend.services.training_service import TrainingDataService

from ferreteria_backend.ml.inference.predictor import predict_image
from ferreteria_backend.ml.vision.vision_service import VisionService
from ferreteria_backend.api.routes.capture import router as capture_router
# =========================
# 3. STORAGE
# =========================
UPLOAD_DIR = "archive/user_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# =========================
# 4. APP
# =========================
app = FastAPI(title="Ferreteria Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# 5. ROUTERS
# =========================
app.include_router(assistant_router)
app.include_router(capture_router)
# =========================
# 6. HEALTH
# =========================
@app.get("/")
def health():
    return {"status": "ok"}

# =========================
# 7. TRAINING
# =========================
@app.post("/train")
def train_model():
    return TrainingService.train()

@app.post("/retrain")
def retrain_model():
    dataset_status = TrainingDatasetBuilder.build_dataset()
    if dataset_status["status"] != "ok":
        return dataset_status
    return TrainingService.train()

# =========================
# 8. SIMPLE PREDICT (offline)
# =========================
@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()

    filename = f"{uuid.uuid4()}_{file.filename}"
    image_path = os.path.join(UPLOAD_DIR, filename)

    with open(image_path, "wb") as f:
        f.write(image_bytes)

    result = predict_image(image_bytes)

    if result.get("class"):
        TrainingDataService.save_sample(
            image_path=image_path,
            predicted_class=result["class"],
            confidence=result.get("confidence", 0.0)
        )

    return result

# =========================
# 9. VISION
# =========================
@app.post("/vision/analyze")
async def analyze_image(file: UploadFile = File(...)):
    image_bytes = await file.read()
    return VisionService.analyze_image(image_bytes)

@app.post("/vision/video")
async def analyze_video(file: UploadFile = File(...)):
    video_bytes = await file.read()
    return VisionService.analyze_video(video_bytes)
