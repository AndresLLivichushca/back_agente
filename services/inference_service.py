import os
import torch
from sqlalchemy.orm import Session

from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import MLModel, Product
from ferreteria_backend.ml.models.cnn import build_model
from ferreteria_backend.core.logging_config import get_logger

logger = get_logger("InferenceService")


class InferenceService:

    @staticmethod
    def load_latest_model():
        db: Session = SessionLocal()
        try:
            logger.info("🔍 Buscando último modelo entrenado")

            model_record = (
                db.query(MLModel)
                .order_by(MLModel.created_at.desc())
                .first()
            )

            if not model_record:
                logger.warning("❌ No hay modelos registrados en BD")
                return None, None, None

            model_path = model_record.model_path
            logger.info(f"📦 Modelo encontrado en BD: {model_path}")

            if not os.path.exists(model_path):
                logger.error(f"❌ Modelo no existe en disco: {model_path}")
                return None, None, None

            checkpoint = torch.load(model_path, map_location="cpu")
            logger.info("📥 Checkpoint cargado en memoria")

            # =========================
            # MODELO MODERNO
            # =========================
            if isinstance(checkpoint, dict) and "state_dict" in checkpoint:
                classes = checkpoint.get(
                    "classes",
                    [
                        "adidas_samba",
                        "nike_air_force_1_low",
                        "puma_suede_classic",
                        "vans_old_skool"
                    ]
                )

                logger.info(f"🏷️ Clases del modelo: {classes}")

                model = build_model(num_classes=len(classes))
                model.load_state_dict(checkpoint["state_dict"])

                logger.info("✅ Modelo cargado desde state_dict correctamente")

            # =========================
            # MODELO LEGADO
            # =========================
            else:
                logger.warning("⚠️ Modelo legado detectado, usando clases por defecto")

                classes = [
                    "adidas_samba",
                    "nike_air_force_1_low",
                    "puma_suede_classic",
                    "vans_old_skool"
                ]

                model = build_model(num_classes=len(classes))
                model.load_state_dict(checkpoint)

            model.eval()
            logger.info("🧠 Modelo listo para inferencia (eval mode)")

            return model, model_record.model_name, classes

        finally:
            db.close()

    # =========================
    # INFERENCIA
    # =========================
    @staticmethod
    def predict(image_tensor):
        logger.info("🤖 Iniciando inferencia CNN")

        model, model_name, classes = InferenceService.load_latest_model()

        if model is None:
            logger.warning("❌ Inferencia cancelada: no hay modelo")
            return None

        with torch.no_grad():
            outputs = model(image_tensor)
            probs = torch.softmax(outputs, dim=1)
            confidence, predicted_idx = torch.max(probs, 1)

        logger.info("📊 Resultado bruto inferencia:")
        logger.info(f"Índice predicho: {predicted_idx.item()}")
        logger.info(f"Confianza: {float(confidence.item())}")
        logger.info(f"Modelo usado: {model_name}")

        return {
            "class_idx": predicted_idx.item(),
            "confidence": float(confidence.item()),
            "model_used": model_name,
            "classes": classes
        }

    # =========================
    # PIPELINE FINAL
    # =========================
    @staticmethod
    def predict_and_resolve(image_tensor):
        logger.info("🔗 Iniciando pipeline predict_and_resolve")

        inference = InferenceService.predict(image_tensor)

        if not inference:
            logger.warning("❌ Pipeline abortado: inferencia nula")
            return None

        class_idx = inference["class_idx"]
        class_name = inference["classes"][class_idx]

        # Normalización
        brand = class_name.split("_")[0].title()
        model_name = class_name.replace("_", " ")

        logger.info("🧠 Resultado inferencia final:")
        logger.info(f"Clase predicha: {class_name}")
        logger.info(f"Brand normalizado: {brand}")
        logger.info(f"Modelo normalizado: {model_name}")
        logger.info(f"Confidence: {inference['confidence']}")

        db: Session = SessionLocal()
        try:
            logger.info("🔎 Buscando producto real en BD")

            product = (
                db.query(Product)
                .filter(Product.model.ilike(f"%{model_name}%"))
                .first()
            )

            if not product:
                logger.warning(f"⚠️ No se encontró producto para clase {class_name}")

                return {
                    "brand": brand,
                    "model": model_name,
                    "confidence": inference["confidence"],
                    "model_used": inference["model_used"],
                    "products": []
                }

            logger.info("✅ Producto encontrado en BD")
            logger.info(f"Producto: {product.brand} {product.model}")
            logger.info(f"SKU: {product.product_code}")

            return {
                "brand": product.brand,
                "model": product.model,
                "confidence": inference["confidence"],
                "model_used": inference["model_used"],
                "products": [
                    {
                        "product_code": product.product_code,
                        "brand": product.brand,
                        "model": product.model,
                        "confidence": inference["confidence"],
                        "source": "ml+db"
                    }
                ]
            }

        finally:
            db.close()
            logger.info("🔚 Fin predict_and_resolve")
