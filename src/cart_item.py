from dataclasses import dataclass
from src.product import Product


@dataclass
class CartItem:
    product: Product
    qty: int = 1

    def subtotal(self):
        return self.product.price * self.qty