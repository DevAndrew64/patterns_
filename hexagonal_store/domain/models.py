from dataclasses import dataclass
from datetime import datetime
from typing import List

@dataclass
class Product:
    id: int
    name: str
    price: float
    
@dataclass
class Order:
    id: int
    products: List[Product]
    created_ad = datetime
    total: float = 0.0
    
    def calculate_total(self):
        self.total = sum(p.price for p in self.products)
        return self.total