class Product:

    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id


class Customer:

    def __init__(self, name, email):
        self.name = name
        self.email = email


class ShoppingCart:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product.name, "added to cart")

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
            print(product.name, "removed from cart")
        else:
            print("Product not found!")

    def calculate_total(self):
        total = 0

        for product in self.products:
            total += product.price

        return total


class Order:

    def __init__(self, customer, cart):
        self.customer = customer
        self.products = cart.products.copy()
        self.total = cart.calculate_total()

    def show_order_details(self):
        print("\n===== Order Details =====")
        print("Customer:", self.customer.name)
        print("Email:", self.customer.email)

        print("\nProducts:")

        for product in self.products:
            print(product.name, "- $", product.price)

        print("Total Price: $", self.total)


# Create products
p1 = Product("Lipstick", 200, "B020")
p2 = Product("Eyesliner", 20, "C098")
p3 = Product("Lashes", 15, "L908")

# Create customer
customer = Customer("Cheata", "imheangsocheata1900@gmail.com")

# Create shopping cart
cart = ShoppingCart()

cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)

cart.remove_product(p2)

# Create order
order = Order(customer, cart)

order.show_order_details()