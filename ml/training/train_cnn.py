import torch
import os
import asyncio
from torch.utils.data import DataLoader, random_split
import torch.nn as nn
import torch.optim as optim
import mlflow

from ferreteria_backend.ml.data.dataset import SneakersDataset
from ferreteria_backend.ml.data.transforms import train_transforms, val_transforms
from ferreteria_backend.ml.models.cnn import build_model
from ferreteria_backend.database.models.agente_models import MLModel
from ferreteria_backend.database.session import AsyncSessionLocal

# =====================
# CONFIG
# =====================
DATASET_ROOT = r"C:\Users\ASUS\Documents\APRENDIZAJE\PROYECTO_AGENTE\archive\sneakers-dataset"
CHECKPOINT_DIR = "ferreteria_backend/ml/models/checkpoints"
os.makedirs(CHECKPOINT_DIR, exist_ok=True)

CLASSES = [
    "adidas_samba",
    "nike_air_force_1_low",
    "puma_suede_classic",
    "vans_old_skool"
]

EPOCHS = 20
BATCH_SIZE = 32
LR = 1e-4

device = "cuda" if torch.cuda.is_available() else "cpu"

# =====================
# DATASET
# =====================
full_dataset = SneakersDataset(
    root_dir=DATASET_ROOT,
    classes=CLASSES,
    transform=train_transforms
)

train_size = int(0.8 * len(full_dataset))
val_size = len(full_dataset) - train_size

train_ds, val_ds = random_split(full_dataset, [train_size, val_size])
val_ds.dataset.transform = val_transforms

train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True)
val_loader = DataLoader(val_ds, batch_size=BATCH_SIZE)

# =====================
# MODEL
# =====================
model = build_model(num_classes=len(CLASSES)).to(device)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=LR)

# =====================
# EVALUATION
# =====================
def evaluate(model, loader):
    model.eval()
    correct, total = 0, 0

    with torch.no_grad():
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            preds = model(x)
            _, predicted = preds.max(1)
            total += y.size(0)
            correct += (predicted == y).sum().item()

    return correct / total

# =====================
# ASYNC DB REGISTER
# =====================
async def register_model(model_path: str):
    async with AsyncSessionLocal() as db:
        record = MLModel(
            model_name="cnn_sneakers",
            model_path=model_path
        )
        db.add(record)
        await db.commit()

# =====================
# TRAINING
# =====================
mlflow.set_experiment("sneakers_cnn_cpu")

with mlflow.start_run():
    mlflow.log_param("epochs", EPOCHS)
    mlflow.log_param("batch_size", BATCH_SIZE)
    mlflow.log_param("optimizer", "Adam")
    mlflow.log_param("lr", LR)
    mlflow.log_param("classes", CLASSES)

    for epoch in range(EPOCHS):
        model.train()
        total_loss = 0.0

        for x, y in train_loader:
            x, y = x.to(device), y.to(device)

            optimizer.zero_grad()
            preds = model(x)
            loss = criterion(preds, y)
            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        val_acc = evaluate(model, val_loader)

        mlflow.log_metric("loss", total_loss, step=epoch)
        mlflow.log_metric("val_accuracy", val_acc, step=epoch)

        print(
            f"Epoch {epoch + 1}/{EPOCHS} | "
            f"Loss: {total_loss:.4f} | Val Acc: {val_acc:.4f}"
        )

    # =====================
    # SAVE MODEL
    # =====================
    model_path = os.path.join(CHECKPOINT_DIR, "cnn_sneakers_full.pt")

    torch.save(
        {
            "state_dict": model.state_dict(),
            "classes": CLASSES
        },
        model_path
    )

    mlflow.log_artifact(model_path)

    # 👇 AQUÍ SE REGISTRA BIEN
    asyncio.run(register_model(model_path))

print("✅ Modelo entrenado, guardado y registrado correctamente")
