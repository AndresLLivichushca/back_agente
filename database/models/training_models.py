from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.sql import func
from ferreteria_backend.database.connection import Base

class TrainingSample(Base):
    __tablename__ = "training_samples"

    id = Column(Integer, primary_key=True)
    image_path = Column(String(255), nullable=False)

    predicted_class = Column(String(150))
    true_class = Column(String(150))

    confidence = Column(Float, default=0.0)
    used_for_training = Column(Boolean, default=False)

    created_at = Column(DateTime, server_default=func.now())
