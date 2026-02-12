from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    id: str
    name: str
    category: str
    brand: str
    price: float
    stock: int
    barcode: Optional[str] = None
