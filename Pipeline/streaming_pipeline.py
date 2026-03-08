import json
import os

# Get the project root based on current file
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

# Storage folder path
STORAGE_FOLDER = os.path.join(PROJECT_ROOT, "Storage")
ORDERS_FILE = os.path.join(STORAGE_FOLDER, "orders.json")

# Check if orders.json exists
if not os.path.exists(ORDERS_FILE):
    print("No data found. Run producer first.")
    exit()

orders = []

# Read all orders
with open(ORDERS_FILE, "r") as f:
    for line in f:
        orders.append(json.loads(line))

print(f"Total Orders: {len(orders)}")

# Simple analytics: count products
product_count = {}
for order in orders:
    product = order["product"]
    product_count[product] = product_count.get(product, 0) + 1

print("\nProduct Sales Count:")
for product, count in product_count.items():
    print(f"{product}: {count}")