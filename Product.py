from abc import ABC, abstractmethod
import os

API_KEY = os.getenv("WAREHOUSE_API_KEY")

class Location:
    def __init__(self, aisle, shelf):
        self.aisle = aisle
        self.shelf = shelf

    def get_code(self):
        return f"Zone-{self.aisle}-Rack{self.shelf}"

class BaseProduct(ABC):
    def __init__(self, sku, name, price):
        self.sku = sku
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_tax(self):
        pass

class StockItem(BaseProduct):
    def __init__(self, sku, name, price, qty, aisle, shelf):
        super().__init__(sku, name, price)
        self._qty = max(0, qty)
        self.location = Location(aisle, shelf)

    def calculate_tax(self):
        return self.price * 0.18

if __name__ == "__main__":
    p = StockItem("SKU-99", "Router", 4500, 10, "A", "4")

    print("Product:", p.name)
    print("Location:", p.location.get_code())
    print("Tax:", p.calculate_tax())