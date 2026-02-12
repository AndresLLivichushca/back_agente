from ferreteria_backend.services.capture_service import CaptureService
from ferreteria_backend.services.sales_agent import SalesAgent
from ferreteria_backend.services.inference_service import InferenceService
from ferreteria_backend.services.openai_service import OpenAIService
from ferreteria_backend.services.conversation_memory import ConversationMemory

from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import ClientRequest, InferenceLog, RefinedScript
from ferreteria_backend.core.logging_config import get_logger

logger = get_logger("AssistantService")


class AssistantService:

    async def analyze(self, conversation_id, text, image, video, audio):

        logger.info("=== INICIO ANALYZE ASSISTANT ===")
        logger.info(f"conversation_id: {conversation_id}")

        db = SessionLocal()

        try:
            # =========================
            # 🧠 0️⃣ OBTENER MEMORIA
            # =========================
            state = ConversationMemory.get_state(conversation_id)
            logger.info(f"🧠 Estado de memoria inicial: {state}")

            # =========================
            # 1️⃣ CAPTURA MULTIMODAL
            # =========================
            capture_result = await CaptureService.process(
                text=text,
                image=image,
                audio=audio
            )

            combined_text = capture_result["text"]
            image_tensor = capture_result["image_tensor"]

            logger.info("📝 Texto consolidado para procesamiento:")
            logger.info(f"> {combined_text}")
            logger.info(f"Imagen presente: {image_tensor is not None}")

            # =========================
            # 2️⃣ GUARDAR REQUEST
            # =========================
            client_request = ClientRequest(
                conversation_id=conversation_id,
                text_input=combined_text,
                image_path=image.filename if image else None,
                audio_path=audio.filename if audio else None
            )
            db.add(client_request)
            db.commit()
            db.refresh(client_request)

            logger.info(f"📥 ClientRequest guardado (id={client_request.id})")

            # =========================
            # 3️⃣ INFERENCIA (SOLO SI HAY IMAGEN)
            # =========================
            detected_products = []

            if image_tensor is not None:
                logger.info("🤖 Ejecutando inferencia ML")
                inference_result = InferenceService.predict_and_resolve(image_tensor)

                if inference_result:
                    detected_products = inference_result["products"]

                    logger.info("🤖 Resultado inferencia:")
                    logger.info(inference_result)

                    db.add(InferenceLog(
                        request_id=client_request.id,
                        predicted_brand=inference_result["brand"],
                        predicted_model=inference_result["model"],
                        confidence=inference_result["confidence"],
                        model_used=inference_result["model_used"]
                    ))
                    db.commit()
                else:
                    logger.info("🤖 Inferencia sin resultados")
            else:
                logger.info("🤖 Inferencia omitida (no hay imagen)")

            # =========================
            # 4️⃣ SALES AGENT
            # =========================
            sales_result = SalesAgent.generate_refined_script(
                user_text=combined_text,
                detected_products=detected_products,
                memory_state=state
            )

            logger.info("🧠 Resultado SalesAgent:")
            logger.info(f"Intent: {sales_result['intent']}")
            logger.info(f"Marca seleccionada: {sales_result.get('selected_brand')}")

            logger.info("Productos finales:")
            for p in sales_result["products"]:
                logger.info(f"- {p}")

            logger.info("📄 TEXTO BASE (antes de OpenAI):")
            logger.info(sales_result["refined_text"])

            # =========================
            # 🧠 5️⃣ ACTUALIZAR MEMORIA
            # =========================
            ConversationMemory.update_state(
                conversation_id,
                intent=sales_result["intent"],
                last_brand=sales_result.get("selected_brand"),
                last_products=sales_result.get("products", [])
            )

            logger.info("🧠 Memoria actualizada")

            # =========================
            # 6️⃣ OPENAI (MEJORA TEXTO)
            # =========================
            refined_text_ai = OpenAIService.improve_text(
                sales_result["refined_text"]
            )

            logger.info("✨ TEXTO FINAL (después de OpenAI):")
            logger.info(refined_text_ai)

            # =========================
            # 7️⃣ GUARDAR RESPUESTA
            # =========================
            db.add(RefinedScript(
                request_id=client_request.id,
                refined_text=refined_text_ai
            ))
            db.commit()

            logger.info("💾 Respuesta guardada en BD")

            # =========================
            # 8️⃣ RESPUESTA FINAL
            # =========================
            logger.info("✅ Respuesta final lista para API")

            return {
                "conversation_id": conversation_id,
                "intent": sales_result["intent"],
                "refined_text": refined_text_ai,
                "products": sales_result["products"]
            }

        finally:
            db.close()
            logger.info("=== FIN ANALYZE ASSISTANT ===")
