import copy
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("inventory.json")
DEFAULT_INVENTORY = [
    {"id": 101, "name": "M3 Pro MacBook", "category": "Electronics", "price": 1999.99, "stock": 12},
    {"id": 102, "name": "MX Master 3S Mouse", "category": "Electronics", "price": 99.99, "stock": 45},
    {"id": 103, "name": "Ergonomic Desk Chair", "category": "Furniture", "price": 349.50, "stock": 8},
    {"id": 104, "name": "34-inch UltraWide Monitor", "category": "Electronics", "price": 699.00, "stock": 0},
    {"id": 105, "name": "Keychron Keyboard", "category": "Electronics", "price": 129.99, "stock": 25},
]


def load_inventory():
    """Load saved inventory, creating a sample file on first run."""
    if not DATA_FILE.exists():
        inventory = copy.deepcopy(DEFAULT_INVENTORY)
        save_inventory(inventory)
        return inventory

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            inventory = json.load(file)
        if not isinstance(inventory, list):
            raise ValueError("Inventory data must be a list.")
        return inventory
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Could not read inventory.json: {error}")
        print("The existing file has not been overwritten. Using sample data for this session.")
        return copy.deepcopy(DEFAULT_INVENTORY)


def save_inventory(inventory):
    """Save inventory records as readable JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)


def display_products(products):
    if not products:
        print("No matching products found.")
        return
    print("\n" + "-" * 78)
    print(f"{'ID':<8}{'PRODUCT':<27}{'CATEGORY':<18}{'PRICE':>10}{'STOCK':>10}")
    print("-" * 78)
    for product in products:
        print(
            f"{product['id']:<8}{product['name']:<27}{product['category']:<18}"
            f"{product['price']:>10.2f}{product['stock']:>10}"
        )
    print("-" * 78)


def add_product(inventory):
    try:
        product_id = int(input("Product ID: "))
        if product_id < 1 or any(p["id"] == product_id for p in inventory):
            print("Enter a positive product ID that is not already in use.")
            return inventory
        name = input("Product name: ").strip()
        category = input("Category: ").strip()
        price = float(input("Price: "))
        stock = int(input("Stock quantity: "))
        if not name or not category or price < 0 or stock < 0:
            print("Name and category are required; price and stock cannot be negative.")
            return inventory
        inventory.append({
            "id": product_id, "name": name, "category": category,
            "price": price, "stock": stock
        })
        save_inventory(inventory)
        print("Product added successfully.")
    except ValueError:
        print("Invalid input. ID and stock must be whole numbers; price must be numeric.")
    return inventory


def update_stock(inventory):
    try:
        product_id = int(input("Product ID to update: "))
        new_stock = int(input("New stock quantity: "))
        if new_stock < 0:
            print("Stock cannot be negative.")
            return inventory
        for product in inventory:
            if product["id"] == product_id:
                product["stock"] = new_stock
                save_inventory(inventory)
                print("Stock updated successfully.")
                return inventory
        print("Product not found.")
    except ValueError:
        print("Please enter valid whole numbers.")
    return inventory


def delete_product(inventory):
    try:
        product_id = int(input("Product ID to delete: "))
    except ValueError:
        print("Please enter a valid product ID.")
        return inventory

    updated = [product for product in inventory if product["id"] != product_id]
    if len(updated) == len(inventory):
        print("Product not found.")
    else:
        save_inventory(updated)
        print("Product deleted successfully.")
    return updated


def search_products(inventory, field, prompt):
    query = input(prompt).strip().casefold()
    if not query:
        print("Please enter a search term.")
        return
    matches = [p for p in inventory if query in str(p[field]).casefold()]
    display_products(matches)


def main():
    inventory = load_inventory()
    actions = {
        "1": lambda: display_products(inventory),
        "2": lambda: add_product(inventory),
        "3": lambda: update_stock(inventory),
        "4": lambda: delete_product(inventory),
        "5": lambda: search_products(inventory, "name", "Search product name: "),
        "6": lambda: search_products(inventory, "category", "Search category: "),
        "7": lambda: display_products([p for p in inventory if p["stock"] > 0]),
    }

    while True:
        print("\n" + "=" * 12 + " INVENTORY MANAGEMENT " + "=" * 12)
        print("1. View all products\n2. Add product\n3. Update stock")
        print("4. Delete product\n5. Search by name\n6. Search by category")
        print("7. View in-stock products\n8. Exit")
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Inventory saved. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            result = action()
            if choice in {"2", "3", "4"}:
                inventory = result
                actions["1"] = lambda: display_products(inventory)
                actions["5"] = lambda: search_products(inventory, "name", "Search product name: ")
                actions["6"] = lambda: search_products(inventory, "category", "Search category: ")
                actions["7"] = lambda: display_products([p for p in inventory if p["stock"] > 0])
        else:
            print("Invalid choice. Please select a number from 1 to 8.")


if __name__ == "__main__":
    main()
