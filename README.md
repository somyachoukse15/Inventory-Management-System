# Inventory Management System

A menu-driven **Inventory Management System** built with Python. Manage a small product catalogue, search products, and track stock quantities. Data is saved locally in JSON so it remains available after the program closes.

## Features
- View all products in a formatted table
- Add products with unique IDs
- Update stock quantities
- Delete products by ID
- Search products by name or category
- View products currently in stock
- Save and reload inventory using `inventory.json`
- Validate common input errors and handle missing records

## Tech stack and concepts
- Python 3, JSON and file handling
- Functions, lists, and dictionaries
- CRUD operations, filtering, loops, and conditionals
- Input validation

## Project structure
```text
Inventory-Management-System/
├── ims.py
├── inventory.json (created automatically on first run)
└── README.md
```

## Run locally
```bash
git clone https://github.com/somyachoukse15/Inventory-Management-System.git
cd Inventory-Management-System
python ims.py
```
No third-party packages are required. The application creates `inventory.json` with sample products on the first run.

## Data storage
Changes are written to `inventory.json` after adding, updating, or deleting products.

## Current scope
This is a local command-line learning project. It is not a production inventory platform and does not include a database server, user accounts, barcode support, or a graphical interface.

## Possible next improvements
- Add low-stock alerts and product sorting
- Add CSV export and import
- Use SQLite for structured storage
- Add automated tests
- Build a dashboard for inventory analytics

## Author
**Somya Choukse** — B.Tech CSE, Data Science

[GitHub Profile](https://github.com/somyachoukse15)
