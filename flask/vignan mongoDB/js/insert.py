from pymongo import MongoClient
from datetime import datetime

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create / Use Database
db = client["ecommerce"]

# Create / Use Collection
products = db["products"]

# Insert Multiple Products
products.insert_many([
    {
        "name": "Wireless Mouse",
        "price": 799,
        "category": "Electronics",
        "stock": 120,
        "ratings": 4.5,
        "tags": ["computer", "accessory", "wireless"],
        "createdAt": datetime.now()
    },
    {
        "name": "Mechanical Keyboard",
        "price": 2499,
        "category": "Electronics",
        "stock": 80,
        "ratings": 4.8,
        "tags": ["keyboard", "mechanical"],
        "createdAt": datetime.now()
    }
])

print("Products inserted successfully!")