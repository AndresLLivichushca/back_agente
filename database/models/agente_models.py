from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from ..connection import Base

# =========================
# PRODUCTOS (Agente 1)
# =========================
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    product_code = Column(String(100), unique=True, nullable=False)
    brand = Column(String(100), nullable=False)
    model = Column(String(150), nullable=False)
    description = Column(Text)
    image_path = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())


# =========================
# DATASETS
# =========================
class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    version = Column(String(50))
    num_images = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())


# =========================
# MODELOS ML
# =========================
class MLModel(Base):
    __tablename__ = "ml_models"

    id = Column(Integer, primary_key=True)
    model_name = Column(String(150), nullable=False)
    model_version = Column(String(50), nullable=False)
    dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
    model_path = Column(String(255), nullable=False)  
    accuracy = Column(Float)
    created_at = Column(DateTime, server_default=func.now())

# =========================
# REQUEST DEL CLIENTE (INPUT)
# =========================
class ClientRequest(Base):
    __tablename__ = "client_requests"

    id = Column(Integer, primary_key=True)
    conversation_id = Column(String, index=True)
    text_input = Column(Text, nullable=False)
    audio_path = Column(Text)
    image_path = Column(Text)
    created_at = Column(DateTime, server_default=func.now())


# =========================
# INFERENCIA (PROCESO)
# =========================
class InferenceLog(Base):
    __tablename__ = "inference_logs"

    id = Column(Integer, primary_key=True)
    request_id = Column(Integer, ForeignKey("client_requests.id"))
    predicted_brand = Column(String(100))
    predicted_model = Column(String(150))
    confidence = Column(Float)
    model_used = Column(String(100))
    created_at = Column(DateTime, server_default=func.now())


# =========================
# GUION REFINADO (SALIDA)
# =========================
class RefinedScript(Base):
    __tablename__ = "refined_scripts"

    id = Column(Integer, primary_key=True)
    request_id = Column(Integer, ForeignKey("client_requests.id"))
    refined_text = Column(Text, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
