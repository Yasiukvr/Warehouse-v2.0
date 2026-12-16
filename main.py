from dataclasses import dataclass, field
from logging import raiseExceptions


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity

    def __post_init__(self):
        if self.price <= 0:
             raise ValueError("Ціна має бути більша за 0")

        if self.quantity < 0:
            raise ValueError("Кількість має бути більша або дорівнювати 0")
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

@dataclass
class Warehouse:
    products: list[Product] = field(default_factory=list)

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

    def __lt__(self):
        pass

if __name__ == '__main__':

    # product_oil = Product("Олива 5W-30", 450,10)
    # product_oil2 = Product("Олива 10W-40", 650,10)
    # product_oil3 = Product("Олива 15W-30", 750,10)
    #
    # main_warehouse = Warehouse()
    # main_warehouse.add_product(product_oil)
    # main_warehouse.add_product(product_oil3)
    # main_warehouse.add_product(product_oil2)
    #
    #
    # for i in  sorted(main_warehouse.products, key=lambda p: p.price):
    #     print(i)

    # second_warehouse = Warehouse()

    # print(len(main_warehouse.products))
    # print(len(second_warehouse.products))


    # product_filter = Product("Фільтр", 120, 25)
    #
    # print(f"Вартість залишку {product_oil.name} становить {product_oil.total_value()} грн.")
    # print(f"Вартість залишку {product_filter.name} становить {product_filter.total_value()} грн.")
