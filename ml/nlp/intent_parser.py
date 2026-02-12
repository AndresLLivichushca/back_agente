import json
from openai import OpenAI

client = OpenAI()


def parse_intent(text: str) -> dict:
    prompt = f"""
Eres un asistente de un centro comercial especializado en productos de computación
(mouse, teclado, laptop, pendrive, parlantes, etc.).

A partir del texto del usuario, detecta su intención principal.

Texto:
"{text}"

Devuelve SOLO JSON válido, sin texto adicional, con este formato exacto:
{{
  "intent": "search_product | compare_products | greeting | other",
  "product": string | null,
  "preferences": {{
    "brand": string | null,
    "use_case": string | null
  }}
}}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    raw = response.choices[0].message.content.strip()

    # 🛡️ PROTECCIÓN CRÍTICA
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {
            "intent": "other",
            "product": None,
            "preferences": {
                "brand": None,
                "use_case": None
            }
        }
