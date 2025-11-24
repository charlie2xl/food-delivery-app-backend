import json
import os
from typing import Dict, List, Optional

DB_FILE = "db.json"

def init_db():
    """Initialize the database file if it doesn't exist"""
    if not os.path.exists(DB_FILE):
        initial_data = {
            "users": [],
            "otps": [],
            "categories": [],
            "food_items": [],
            "restaurants": [],
            "orders": []
        }
        with open(DB_FILE, 'w') as f:
            json.dump(initial_data, f, indent=4)

def read_db() -> Dict:
    """Read the entire database"""
    init_db()
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def write_db(data: Dict):
    """Write data to the database"""
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def saveuser(user: Dict):
    """Save a user to the database"""
    print("Saving user:", user)
    db = read_db()
    db["users"].append(user)
    write_db(db)
    return user

def saveotp(otp: Dict):
    """Save an OTP to the database"""
    print("Saving OTP:", otp)
    db = read_db()
    db["otps"].append(otp)
    write_db(db)
    return otp

def savecategory(category: Dict):
    """Save a category to the database"""
    print("Saving category:", category)
    db = read_db()
    db["categories"].append(category)
    write_db(db)
    return category

def savefooditem(food_item: Dict):
    """Save a food item to the database"""
    print("Saving food item:", food_item)
    db = read_db()
    db["food_items"].append(food_item)
    write_db(db)
    return food_item

def saverestaurant(restaurant: Dict):
    """Save a restaurant to the database"""
    print("Saving restaurant:", restaurant)
    db = read_db()
    db["restaurants"].append(restaurant)
    write_db(db)
    return restaurant

def saveorder(order: Dict):
    """Save an order to the database"""
    print("Saving order:", order)
    db = read_db()
    db["orders"].append(order)
    write_db(db)
    return order

