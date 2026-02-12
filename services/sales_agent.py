from typing import List, Dict, Union, Optional
from ferreteria_backend.core.logging_config import get_logger
from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models.agente_models import Product

logger = get_logger("SalesAgent")


class SalesAgent:
    """
    Agente vendedor inteligente.
    """

    KNOWN_BRANDS = ["nike", "adidas", "puma", "vans"]

    @staticmethod
    def generate_refined_script(
        user_text: str,
        detected_products: List[Union[Dict, str]],
        memory_state: Optional[Dict] = None
    ) -> Dict:

        logger.info("🧠 Iniciando SalesAgent")
        logger.info(f"Texto usuario: {user_text}")
        logger.info(f"Memoria recibida: {memory_state}")
        logger.info(f"Productos detectados ML: {detected_products}")

        user_text = user_text or ""
        text_lower = user_text.lower()

        # =========================
        # 1️⃣ INTENCIÓN
        # =========================
        intent = SalesAgent._detect_intent(text_lower)
        logger.info(f"🎯 Intent detectado: {intent}")

        # =========================
        # 2️⃣ MARCA DESDE TEXTO
        # =========================
        brand_from_text = SalesAgent._extract_brand_from_text(text_lower)
        logger.info(f"Marca desde texto: {brand_from_text}")

        # =========================
        # 3️⃣ MARCA DESDE ML
        # =========================
        brand_from_ml = SalesAgent._extract_brand_from_ml(detected_products)
        logger.info(f"Marca desde ML: {brand_from_ml}")

        # =========================
        # 4️⃣ MARCA DESDE MEMORIA
        # =========================
        memory_brand = memory_state.get("last_brand") if memory_state else None
        logger.info(f"Marca desde memoria: {memory_brand}")

        selected_brand = brand_from_text or memory_brand or brand_from_ml
        logger.info(f"✅ Marca final seleccionada: {selected_brand}")

        # =========================
        # 5️⃣ CONSULTA BD
        # =========================
        products_db = SalesAgent._query_products(selected_brand)

        logger.info("🗄️ Productos obtenidos de BD:")
        for p in products_db:
            logger.info(f"- {p['brand']} {p['model']} ({p['product_code']})")

        # =========================
        # 6️⃣ RECOMENDACIONES
        # =========================
        alternatives = SalesAgent._recommend_alternatives(selected_brand)

        logger.info("🔁 Alternativas sugeridas:")
        for p in alternatives:
            logger.info(f"- {p['brand']} {p['model']}")

        # =========================
        # 7️⃣ MENSAJE FINAL
        # =========================
        refined_text = SalesAgent._build_sales_message(
            user_text=user_text,
            intent=intent,
            main_products=products_db,
            alternatives=alternatives,
            selected_brand=selected_brand
        )

        logger.info("🗣️ TEXTO GENERADO POR SALES AGENT:")
        logger.info(refined_text)

        return {
            "intent": intent,
            "selected_brand": selected_brand,
            "refined_text": refined_text,
            "products": products_db + alternatives
        }

    # ======================================================
    # 🔍 INTENCIÓN
    # ======================================================
    @staticmethod
    def _detect_intent(text: str) -> str:
        if any(w in text for w in ["precio", "cuesta", "vale", "comprar"]):
            return "consulta_compra"
        if any(w in text for w in ["oferta", "descuento", "promoción"]):
            return "consulta_promociones"
        if any(w in text for w in ["comparar", "mejor", "recomiendas"]):
            return "comparacion_productos"
        if any(w in text for w in ["diario", "caminar", "uso", "comodos"]):
            return "consulta_uso_producto"
        return "consulta_general"

    # ======================================================
    # 🏷️ MARCA TEXTO
    # ======================================================
    @staticmethod
    def _extract_brand_from_text(text: str) -> Optional[str]:
        for brand in SalesAgent.KNOWN_BRANDS:
            if brand in text:
                logger.info(f"📝 Marca detectada desde texto: {brand}")
                return brand
        return None

    # ======================================================
    # 🧠 MARCA ML
    # ======================================================
    @staticmethod
    def _extract_brand_from_ml(
        detected_products: List[Union[Dict, str]]
    ) -> Optional[str]:
        for p in detected_products:
            if isinstance(p, dict):
                return p.get("brand", "").lower()
            if isinstance(p, str):
                return p.split("_")[0].lower()
        return None

    # ======================================================
    # 🗄️ BD
    # ======================================================
    @staticmethod
    def _query_products(brand: Optional[str]) -> List[Dict]:
        db = SessionLocal()
        try:
            query = db.query(Product)
            if brand:
                query = query.filter(Product.brand.ilike(f"%{brand}%"))

            return [
                {
                    "brand": p.brand,
                    "model": p.model,
                    "product_code": p.product_code,
                    "image_path": p.image_path,
                    "confidence": None,          # 🔑 CLAVE
                    "source": "database"
                }
                for p in query.limit(3).all()
            ]
        finally:
            db.close()

    # ======================================================
    # 🔁 ALTERNATIVAS
    # ======================================================
    @staticmethod
    def _recommend_alternatives(brand: Optional[str]) -> List[Dict]:
        if not brand:
            return []

        db = SessionLocal()
        try:
            results = (
                db.query(Product)
                .filter(Product.brand.ilike(f"%{brand}%") == False)
                .limit(2)
                .all()
            )

            return [
                {
                    "brand": p.brand,
                    "model": p.model,
                    "product_code": p.product_code,
                    "image_path": p.image_path,
                    "confidence": None,          # 🔑 CLAVE
                    "source": "recommendation"
                }
                for p in results
            ]
        finally:
            db.close()

    # ======================================================
    # 🗣️ MENSAJE
    # ======================================================
    @staticmethod
    def _build_sales_message(
        user_text: str,
        intent: str,
        main_products: List[Dict],
        alternatives: List[Dict],
        selected_brand: Optional[str]
    ) -> str:

        message = f"Entiendo que buscas lo siguiente:\n\"{user_text.strip()}\"\n\n"

        if main_products:
            message += "🔹 Basado en lo que me comentas, te recomiendo:\n"
            for p in main_products:
                message += f"- {p['brand']} {p['model']} (código: {p['product_code']})\n"

        if alternatives:
            message += "\n🔁 Como alternativas similares también podrías considerar:\n"
            for p in alternatives:
                message += f"- {p['brand']} {p['model']} (código: {p['product_code']})\n"

        if intent == "consulta_uso_producto":
            message += "\nEstos modelos son cómodos para uso diario y caminatas largas."
        elif intent == "comparacion_productos":
            message += "\nPuedo ayudarte a compararlos en comodidad, estilo o precio."
        elif intent == "consulta_promociones":
            message += "\nPuedo revisar si alguno tiene promociones activas."
        else:
            message += "\nSi deseas más detalles o ver otras opciones, dime qué buscas."

        return message
