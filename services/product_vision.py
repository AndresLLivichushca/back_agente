from openai import OpenAI
import os
import base64
import json

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_product_image(image_bytes: bytes) -> dict:
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": (
                            "Identifica el producto de la imagen. "
                            "Responde SOLO en JSON con las claves:\n"
                            "category, use, keywords.\n"
                            "Ejemplo:\n"
                            "{ \"category\": \"mouse\", \"use\": \"oficina\", "
                            "\"keywords\": [\"inalambrico\", \"logitech\"] }"
                        )
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/jpeg;base64,{image_base64}"
                    }
                ]
            }
        ]
    )

    try:
        return json.loads(response.output_text)
    except Exception:
        return {
            "category": None,
            "use": None,
            "keywords": []
        }
