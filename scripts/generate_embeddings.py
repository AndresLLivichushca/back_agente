import os
from openai import OpenAI
from sqlalchemy.orm import Session

from ferreteria_backend.database.session import SessionLocal
from ferreteria_backend.database.models import Product   # 👈 IMPORT CORRECTO

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_embedding(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

def run():
    db: Session = SessionLocal()

    products = db.query(Product).filter(Product.embedding == None).all()

    for p in products:
        text = f"{p.name}. {p.description or ''}. {p.category or ''}"
        p.embedding = generate_embedding(text)
        db.add(p)

    db.commit()
    db.close()
    print("✅ Embeddings generados correctamente")

if __name__ == "__main__":
    run()