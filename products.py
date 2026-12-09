"""Module defining the Product class for the BestBuy store."""


class Product:
    """Represents a product available in the store."""

    def __init__(self, name, price, quantity):
        if not name or not isinstance(name, str) or name.strip() == "":
            raise ValueError("Product name cannot be empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True

    def get_quantity(self) -> int:
        """Return the current stock quantity of the product."""
        return self.quantity

    def set_quantity(self, quantity):
        """Update product quantity and deactivate if it reaches zero."""
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """Return True if the product is active, False otherwise."""
        return self.active

    def activate(self):
        """Activate the product."""
        self.active = True

    def deactivate(self):
        """Deactivate the product."""
        self.active = False

    def show(self):
        """Print a formatted representation of the product."""
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        """Purchase a given quantity, update stock, and return total price."""
        if not self.active:
            raise ValueError("Cannot buy an inactive product.")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be greater than zero.")
        if quantity > self.quantity:
            raise ValueError("Not enough quantity in stock.")

        total_price = float(self.price * quantity)
        self.set_quantity(self.quantity - quantity)
        return total_price
