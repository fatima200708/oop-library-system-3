from src.cart import ShoppingCart
from src.product import Product
from src.pricing import NoDiscount, PercentageDiscount


products = {
    "1": Product("1", "Laptop", 1000),
    "2": Product("2", "Mouse", 50),
    "3": Product("3", "Keyboard", 80)
}

strategy = NoDiscount()
cart = ShoppingCart(strategy)


while True:

    print("\n1 Add Product")
    print("2 Remove Product")
    print("3 View Subtotal")
    print("4 Checkout (10% Discount)")
    print("5 Exit")

    choice = input("Choose: ")

    if choice == "1":
        sku = input("Enter SKU: ")
        qty = int(input("Quantity: "))

        if sku in products:
            cart.add(products[sku], qty)
            print("Added to cart")

    elif choice == "2":
        sku = input("Enter SKU to remove: ")
        cart.remove(sku)

    elif choice == "3":
        print("Subtotal:", cart.subtotal())

    elif choice == "4":
        cart.strategy = PercentageDiscount(10)
        print("Total after discount:", cart.total())

    elif choice == "5":
        break