import os
from sqlalchemy.orm import Session

from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models.agente_models import Product

DATASET_ROOT = r"C:\Users\ASUS\Documents\APRENDIZAJE\PROYECTO_AGENTE\archive\sneakers-dataset"

CLASSES = {
    "adidas_samba": "ADS",
    "nike_air_force_1_low": "NAF",
    "puma_suede_classic": "PSC",
    "vans_old_skool": "VOS"
}


def populate_products():
    db: Session = SessionLocal()

    try:
        for class_name, code_prefix in CLASSES.items():
            class_dir = os.path.join(DATASET_ROOT, class_name)

            if not os.path.isdir(class_dir):
                continue

            images = sorted([
                f for f in os.listdir(class_dir)
                if f.lower().endswith((".jpg", ".png", ".jpeg"))
            ])

            print(f"📂 {class_name} → {len(images)} imágenes encontradas")

            brand = class_name.split("_")[0]
            model = class_name.replace("_", " ")

            for img_name in images:
                img_number = os.path.splitext(img_name)[0]  # 0001
                product_code = f"{code_prefix}-{img_number}"

                image_path = os.path.join(class_dir, img_name)

                # 🔍 Verificar si ya existe
                exists = (
                    db.query(Product)
                    .filter(Product.product_code == product_code)
                    .first()
                )

                if exists:
                    continue  # ⏭️ saltar duplicados

                product = Product(
                    product_code=product_code,
                    brand=brand,
                    model=model,
                    description=None,
                    image_path=image_path
                )

                db.add(product)

        db.commit()
        print("✅ Productos cargados correctamente")

    except Exception as e:
        db.rollback()
        print("❌ Error al poblar productos:", e)

    finally:
        db.close()


if __name__ == "__main__":
    populate_products()
