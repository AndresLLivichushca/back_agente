import os
import random
import logging

logging.basicConfig(level=logging.INFO)

BASE_DATASET = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../archive/train_data_V2/train_data_V2"
    )
)

# 🔴 ESTE BLOQUE NO EXISTÍA
CATALOG = {
    "martillo": {
        "code": "HAM-001",
        "name": "Martillo",
        "description": "Martillo de acero con mango ergonómico",
        "folder": "martillo"
    },
    "destornillador": {
        "code": "DES-001",
        "name": "Destornillador",
        "description": "Destornillador plano reforzado",
        "folder": "destornillador"
    }
}

def get_product_by_intent(intent: str):
    logging.info(f"[CATALOG] Intent recibido: {intent}")
    logging.info(f"[CATALOG] BASE_DATASET: {BASE_DATASET}")

    if intent not in CATALOG:
        logging.warning("[CATALOG] Intent no existe en catálogo")
        return None

    product = CATALOG[intent]
    folder_path = os.path.join(BASE_DATASET, product["folder"])

    logging.info(f"[CATALOG] Folder buscado: {folder_path}")

    if not os.path.exists(folder_path):
        logging.error("[CATALOG] Carpeta NO existe")
        return None

    images = os.listdir(folder_path)
    logging.info(f"[CATALOG] Imágenes encontradas: {images}")

    if not images:
        return None

    image = random.choice(images)

    image_url = f"/catalog/{product['folder']}/{image}"
    logging.info(f"[CATALOG] Imagen seleccionada: {image_url}")

    return {
        "code": product["code"],
        "name": product["name"],
        "description": product["description"],
        "image": image_url
    }