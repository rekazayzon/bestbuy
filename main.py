"""Main entry point and CLI user interface for the BestBuy store."""

import products
import store


def display_products(active_products):
    """Print a numbered list of all active products."""
    print("------")
    for index, product in enumerate(active_products, start=1):
        print(f"{index}. ", end="")
        product.show()
    print("------")


def handle_order(store_obj):
    """Prompt the user to build a shopping list and process the order."""
    active_products = store_obj.get_all_products()
    if not active_products:
        print("\nNo active products available in store.")
        return

    display_products(active_products)
    print("When you want to finish order, enter empty text.")

    shopping_list = []
    cart_quantities = {}

    while True:
        prod_choice = input("Which product # do you want? ")
        if prod_choice == "":
            break

        amount_choice = input("What amount do you want? ")
        if amount_choice == "":
            break

        try:
            prod_index = int(prod_choice) - 1
            amount = int(amount_choice)
        except ValueError:
            print("Error adding product! Please enter valid numbers.")
            continue

        if not (0 <= prod_index < len(active_products) and amount > 0):
            print("Error adding product! Invalid product number or amount.")
            continue

        selected_product = active_products[prod_index]
        already_in_cart = cart_quantities.get(prod_index, 0)
        available = selected_product.get_quantity() - already_in_cart

        if amount <= available:
            shopping_list.append((selected_product, amount))
            cart_quantities[prod_index] = already_in_cart + amount
            print(f"Product added to list! (Remaining available: {available - amount})")
        else:
            print(f"Error adding product! Only {available} left in stock.")

    if shopping_list:
        try:
            total_price = store_obj.order(shopping_list)
            print("********")
            print(f"Order made! Total payment: ${total_price}")
        except ValueError as err:
            print(f"Order failed: {err}")


def start(store_obj):
    """Run the interactive store menu loop."""
    while True:
        print("\n   Store Menu")
        print("   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ")

        if choice == "1":
            display_products(store_obj.get_all_products())
        elif choice == "2":
            total_items = store_obj.get_total_quantity()
            print(f"\nTotal of {total_items} items in store")
        elif choice == "3":
            handle_order(store_obj)
        elif choice == "4":
            break
        else:
            print("Error with your choice! Try again!")


def main():
    """Initialize default store inventory and start the application."""
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()

