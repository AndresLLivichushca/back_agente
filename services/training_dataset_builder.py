# services/training_dataset_builder.py
import uuid
import shutil
from pathlib import Path

DATASET_PATH = Path("dataset/train")

def save_training_image(file):
    DATASET_PATH.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid.uuid4()}.jpg"
    path = DATASET_PATH / filename

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return str(path)