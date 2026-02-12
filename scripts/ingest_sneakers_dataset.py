import os
import asyncio
from PIL import Image

from ferreteria_backend.database.session import AsyncSessionLocal
from ferreteria_backend.database.models import Dataset, DatasetClass

DATASET_ROOT = r"C:\Users\ASUS\Documents\APRENDIZAJE\PROYECTO_AGENTE\archive\sneakers-dataset"
VALID_EXTENSIONS = (".jpg", ".jpeg", ".png")


async def ingest_dataset():
    print("📦 Registrando dataset en base de datos...")

    async with AsyncSessionLocal() as db:
        dataset = Dataset(
            name="Sneakers Dataset",
            version="v1.0",
            source="Kaggle - Popular Sneakers Classification"
        )

        db.add(dataset)
        await db.commit()
        await db.refresh(dataset)

        for class_name in os.listdir(DATASET_ROOT):
            class_path = os.path.join(DATASET_ROOT, class_name)

            if not os.path.isdir(class_path):
                continue

            images = [
                f for f in os.listdir(class_path)
                if f.lower().endswith(VALID_EXTENSIONS)
            ]

            if not images:
                continue

            sample_image = os.path.join(class_path, images[0])
            with Image.open(sample_image) as img:
                width, height = img.size

            dataset_class = DatasetClass(
                dataset_id=dataset.id,
                class_name=class_name,
                brand=class_name.split("_")[0],
                image_count=len(images),
                image_width=width,
                image_height=height
            )

            db.add(dataset_class)

            print(f"✔ {class_name} → {len(images)} imágenes ({width}x{height})")

        await db.commit()

    print("✅ Dataset ingerido correctamente.")


if __name__ == "__main__":
    asyncio.run(ingest_dataset())
