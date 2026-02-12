# ferreteria_backend/services/semantic_analyzer.py
import torch
import clip
from PIL import Image
from ferreteria_backend.services.ai_service import embed, cosine_similarity
from ferreteria_backend.services.semantic_catalog import CATEGORIES, ATTRIBUTES

THRESHOLD = 0.60


def detect_category(text: str):
    text_vec = embed(text)

    best_match = None
    best_score = 0

    for category, examples in CATEGORIES.items():
        for ex in examples:
            score = cosine_similarity(text_vec, embed(ex))
            if score > best_score:
                best_score = score
                best_match = category

    print(f"[IA] BEST CATEGORY: {best_match} | SCORE: {best_score}")

    return best_match if best_score >= THRESHOLD else None


def detect_attributes(text: str):
    text_vec = embed(text)
    found = []

    for attr, examples in ATTRIBUTES.items():
        for ex in examples:
            score = cosine_similarity(text_vec, embed(ex))
            if score >= THRESHOLD:
                found.append(attr)
                break

    return found

def rank_products_by_semantic(text: str, products: list, top_k: int = 5):
    """
    Rankea productos según similitud semántica
    """
    text_vec = embed(text)
    ranked = []

    for product in products:
        content = f"{product.name}. {product.description or ''}"
        score = cosine_similarity(text_vec, embed(content))
        ranked.append((score, product))

    ranked.sort(key=lambda x: x[0], reverse=True)

    return [p for _, p in ranked[:top_k]]

device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

def get_image_embedding(image_path):
    image = preprocess(Image.open(image_path)).unsqueeze(0).to(device)
    with torch.no_grad():
        embedding = model.encode_image(image)
    return embedding.cpu().numpy()