
class Inventory:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print("Product added successfully!")

    def remove_product(self, sku):
        for product in self.products:
            if product.sku == sku:
                self.products.remove(product)
                print("Product removed successfully!")
                return

        print("Product not found!")

    def find_product(self, sku):
        for product in self.products:
            if product.sku == sku:
                return product

        return None

    def display_products(self):
        if not self.products:
            print("Inventory is empty!")
            return

        for product in self.products:
            print("SKU:", product.sku)
            print("Name:", product.name)
            print("Price:", product.price)
            print("-------------------")
