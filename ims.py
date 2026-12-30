import json
from pathlib import Path

DATA_FILE = Path("inventory.json")
DEFAULT_INVENTORY = [
    {"id": 101, "name": "M3 Pro MacBook", "category": "Electronics", "price": 1999.99, "stock": 12},
    {"id": 102, "name": "MX Master 3S Mouse", "category": "Electronics", "price": 99.99, "stock": 45},
    {"id": 103, "name": "Ergonomic Desk Chair", "category": "Furniture", "price": 349.50, "stock": 8},
    {"id": 104, "name": "34-inch UltraWide Monitor", "category": "Electronics", "price": 699.00, "stock": 0},
    {"id": 105, "name": "Keychron Keyboard", "category": "Electronics", "price": 129.99, "stock": 25},
]


def load_inventory():
    if not DATA_FILE.exists():
        save_inventory(DEFAULT_INVENTORY)
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read inventory.json. Starting with sample inventory.")
        return DEFAULT_INVENTORY.copy()


def save_inventory(inventory):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)


def display_products(products):
    if not products:
        print("No matching products found.")
        return
    print("\n" + "-" * 78)
    print(f"{'ID':<8}{'PRODUCT':<27}{'CATEGORY':<18}{'PRICE':>10}{'STOCK':>10}")
    print("-" * 78)
    for p in products:
        print(f"{p['id']:<8}{p['name']:<27}{p['category']:<18}{p['price']:>10.2f}{p['stock']:>10}")
    print("-" * 78)


def add_product(inventory):
    try:
        product_id = int(input("Product ID: "))
        if any(p["id"] == product_id for p in inventory):
            print("That product ID already exists.")
            return inventory
        name = input("Product name: ").strip()
        category = input("Category: ").strip()
        price = float(input("Price: "))
        stock = int(input("Stock quantity: "))
        if product_id < 1 or not name or not category or price < 0 or stock < 0:
            print("Enter a positive ID, name and category; price and stock cannot be negative.")
            return inventory
        inventory.append({"id": product_id, "name": name, "category": category,
                          "price": price, "stock": stock})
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
    updated = [p for p in inventory if p["id"] != product_id]
    if len(updated) == len(inventory):
        print("Product not found.")
    else:
        save_inventory(updated)
        print("Product deleted successfully.")
    return updated


def search_products(inventory, field, prompt):
    query = input(prompt).strip().casefold()
    display_products([p for p in inventory if query in str(p[field]).casefold()])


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
        else:
            print("Invalid choice. Please select a number from 1 to 8.")


if __name__ == "__main__":
    main()
