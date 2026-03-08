import json
import time
import random
import os
from datetime import datetime

# Get project root automatically
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

# Point directly to Storage folder inside project
STORAGE_FOLDER = os.path.join(PROJECT_ROOT, "Storage")
ORDERS_FILE = os.path.join(STORAGE_FOLDER, "orders.json")

# Ensure Storage folder exists
os.makedirs(STORAGE_FOLDER, exist_ok=True)

PRODUCTS = ["Laptop", "Phone", "Tablet", "Headphones"]

print("Producer started... Saving data to Storage/orders.json")

while True:
    order = {
        "order_id": random.randint(1000, 9999),
        "product": random.choice(PRODUCTS),
        "price": round(random.uniform(50, 1500), 2),
        "timestamp": str(datetime.utcnow())
    }

    # Save to Storage/orders.json
    with open(ORDERS_FILE, "a") as f:
        f.write(json.dumps(order) + "\n")

    print("Saved:", order)

    time.sleep(2)