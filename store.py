"""Module defining the Store class for managing inventory and orders."""


class Store:
    """Represents a store holding a collection of products."""

    def __init__(self, products=None):
        if products is None:
            self.products = []
        else:
            self.products = list(products)

    def add_product(self, product):
        """Add a product to the store inventory."""
        self.products.append(product)

    def remove_product(self, product):
        """Remove a product from the store inventory if present."""
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all products in the store."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list:
        """Return a list of all active products in the store."""
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list) -> float:
        """Process a list of (Product, quantity) tuples and return total cost."""
        total_price = 0.0
        for product, quantity in shopping_list:
            if product not in self.products:
                raise ValueError("Product is not available in this store.")
            total_price += product.buy(quantity)
        return total_price
