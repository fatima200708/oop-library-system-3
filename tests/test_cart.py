from src.cart import ShoppingCart
from src.product import Product
from src.pricing import NoDiscount, PercentageDiscount


def test_add_product():
    cart = ShoppingCart(NoDiscount())
    p = Product("1", "Laptop", 1000)

    cart.add(p, 1)

    assert cart.subtotal() == 1000


def test_quantity():
    cart = ShoppingCart(NoDiscount())
    p = Product("1", "Laptop", 1000)

    cart.add(p, 2)

    assert cart.subtotal() == 2000


def test_discount():
    cart = ShoppingCart(PercentageDiscount(10))
    p = Product("1", "Laptop", 1000)

    cart.add(p, 1)

    assert cart.total() == 900