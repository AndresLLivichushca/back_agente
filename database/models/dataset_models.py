from sqlalchemy import Column, Integer, String, Text
from ferreteria_backend.database.base import Base


class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    version = Column(String, nullable=False)
    source = Column(Text, nullable=True)


class DatasetClass(Base):
    __tablename__ = "dataset_classes"

    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, nullable=False)

    class_name = Column(String, nullable=False)
    brand = Column(String, nullable=True)

    image_count = Column(Integer, default=0)
    image_width = Column(Integer)
    image_height = Column(Integer)
