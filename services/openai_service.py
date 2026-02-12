from openai import OpenAI
client = OpenAI()

class OpenAIService:

    @staticmethod
    def improve_text(text: str) -> str:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Mejora redacción sin inventar info"},
                    {"role": "user", "content": text}
                ],
                temperature=0.3
            )
            return response.choices[0].message.content
        except:
            return text
