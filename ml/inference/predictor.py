import torch
from PIL import Image
from ferreteria_backend.ml.data.transforms import val_transforms
from ferreteria_backend.ml.inference.loader import CLASSES, device


def predict_image(model, image_path):
    image = Image.open(image_path).convert("RGB")
    image = val_transforms(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(image)
        probs = torch.softmax(outputs, dim=1)
        confidence, pred_idx = torch.max(probs, 1)

    return {
        "class_name": CLASSES[pred_idx.item()],
        "confidence": float(confidence.item())
    }
