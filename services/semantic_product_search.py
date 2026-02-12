import os
import numpy as np
from openai import OpenAI
from sqlalchemy.orm import Session
from ferreteria_backend.database.models.product import Product

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def cosine_similarity(a, b):
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def embed_query(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

def search_products(db: Session, query: str, top_k=2):
    query_emb = embed_query(query)

    products = db.query(Product).filter(
        Product.embedding != None,
        Product.active == True
    ).all()

    scored = []
    for p in products:
        score = cosine_similarity(query_emb, p.embedding)
        scored.append((score, p))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in scored[:top_k]]