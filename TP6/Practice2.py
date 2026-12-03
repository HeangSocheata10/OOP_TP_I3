class Product:
    def __init__ (self, name , price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = quantity 
    #Create getter methods
    def get_name(self):
        return self.__name
    def get_price(self):
        return self.__price
    def get_quantity(self):
        return self.__quantity
    #Create a method add_stock(quantity)
    def add_stock(self , quantity):
        if quantity > 0:
            self.__quantity += quantity
        else:
            print("Invalid quantity! It must greater than 0.")
    def remove_stock(self, quantity):

        if quantity <= 0 :
            print("Invalid quantity!")   #preven negative stock
        
        elif quantity > self.__quantity: #prevent negative stock
            print("Not enough stock!")
        else:
            self.__quantity -= quantity
    #Create a methods total_value()
    def total_value(self):
        return self.__price * self.__quantity

    #Create at least three product

p1 = Product("Foundation", 15, 5)
p2 = Product("Lipstick", 17, 10)
p3 = Product("Powder" , 8, 2)

    #Display 
for p in [p1, p2, p3]:
    print("Product:", p.get_name())
    print("Price:", p.get_price())
    print("Quantity:", p.get_quantity())
    print("Total Inventory Value:", p.total_value())



