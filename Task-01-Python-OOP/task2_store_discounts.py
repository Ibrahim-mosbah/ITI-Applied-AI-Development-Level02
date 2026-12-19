from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def discount(self):
        pass

    def final_price(self):
        return self.price - self.discount()


class Electronics(Product):
    def discount(self):
        return self.price * 0.10


class Clothing(Product):
    def discount(self):
        return self.price * 0.25


class Food(Product):
    def discount(self):
        return 0


if __name__ == '__main__':
    cart = [Electronics("Laptop", 10000), Clothing("Shirt", 400), Food("Rice", 50)]

    total = 0
    for p in cart:
        print(f"{p.name}: {p.price} - {int(p.discount())} = {p.final_price()}")
        total += p.final_price()

    print(f"Total = {total}")
