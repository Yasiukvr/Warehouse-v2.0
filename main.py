from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity


#

    # def __init__(self, name, price, quantity):
    #     self.name = name
    #     self.price = price
    #     self.quantity = quantity
    #

    # def sell(self, amount):
    #     if (amount <= 0
    #             or self.quantity < amount):
    #         return False
    #
    #     self.quantity -= amount
    #     return True
    #
    # def __str__(self):
    #     return f"{self.name}: {self.quantity} шт. по {self.price:.2f} грн"


class Warehouse:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def total_value(self):

        total = 0
        for product in self.products:
            total += product.total_value()

        return total

    def find(self, name):

        for product in self.products:
            if product.name == name:
                return product
        return None

if __name__ == '__main__':
    product_oil = Product("Олива 5W-30", 450, 10)

    print(product_oil)


    # product_filter = Product("Фільтр", 120, 25)
    #
    # print(f"Вартість залишку {product_oil.name} становить {product_oil.total_value()} грн.")
    # print(f"Вартість залишку {product_filter.name} становить {product_filter.total_value()} грн.")
