from fastapi import FastAPI, HTTPException
import random
from models import FoodItem, Order, Restaurant, User, category, OTPVerification
from utils import (
    savecategory, savefooditem, saveorder, saverestaurant, 
    saveotp, saveuser, read_db, write_db
)
from fastapi import Form, UploadFile

app = FastAPI(
    title="Food delivery API",
    description="This is a sample API built with FastAPI.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to the Food Delivery API! Here is the docs at /docs"}


@app.post("/signup")
def signup_user(name: str, email: str, password: str):
    # Check if user already exists
    existing_user = get_user_by_email(email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User with this email already exists")
    
    new_user = User(name=name, email=email, password=password)
    saveuser(new_user.to_dict())

    # Generate OTP for the user
    otp_code = str(random.randint(100000, 999999))
    otp = OTPVerification(user_id=new_user.id, code=otp_code)
    saveotp(otp.to_dict())

    return {
        "message": "User signed up successfully. Please verify your email with the OTP sent.",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        },
        "otp": otp_code  # In production, send this via email, not in response
    }


@app.post("/verify-email")
def verify_email(user_id: str, code: str):
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if user is already verified
    if user.get("email_verified"):
        return {"message": "Email already verified"}
    
    # Fetch the OTP from the database
    otp = get_otp_by_user_id(user_id)
    if not otp:
        raise HTTPException(status_code=404, detail="OTP not found. Please request a new one.")
    
    # Verify the OTP code
    if otp["code"] != code:
        raise HTTPException(status_code=400, detail="Invalid OTP code")
    
    # Mark user as verified
    db = read_db()
    for u in db["users"]:
        if u["id"] == user_id:
            u["email_verified"] = True
            break
    write_db(db)
    
    return {"message": "Email verified successfully"}


@app.post("/login")
def login_user(email: str, password: str):
    # Fetch the user from the database using the email
    user = get_user_by_email(email)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if email is verified
    if not user.get("email_verified"):
        raise HTTPException(status_code=403, detail="Please verify your email before logging in")
    
    # Verify password (simple string comparison)
    if user["password"] != password:
        raise HTTPException(status_code=401, detail="Invalid password")
    
    return {
        "message": "User logged in successfully",
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"]
        }
    }

@app.post("/categories")
def create_category(name: str):
    new_category = category(name=name)
    savecategory(new_category.to_dict())
    return {"message": "Category created successfully", "category": new_category.to_dict()}

@app.post("/food-items")
def create_food_item(name: str, description: str, price: float, category_id: str):
    new_food_item = FoodItem(name=name, description=description, price=price, category_id=category_id)
    savefooditem(new_food_item.to_dict())
    return {"message": "Food item created successfully", "food_item": new_food_item.to_dict()}

@app.post("/restaurants")
def create_restaurant(name: str):
    new_restaurant = Restaurant(name=name)
    saverestaurant(new_restaurant.to_dict())
    return {"message": "Restaurant created successfully", "restaurant": new_restaurant.to_dict()}

@app.post("/orders")
def create_order(user_id: str, food_item_ids: list):
    new_order = Order(user_id=user_id, food_item_ids=food_item_ids)
    saveorder(new_order.to_dict())
    return {"message": "Order created successfully", "order": new_order.to_dict()}

def get_user_by_id(user_id: str):
    db = read_db()
    return next((u for u in db.get("users", []) if u["id"] == user_id), None)

def get_otp_by_user_id(user_id: str):
    db = read_db()
    return next((o for o in db.get("otps", []) if o["user_id"] == user_id), None)

def get_user_by_email(email: str):
    db = read_db()
    return next((u for u in db.get("users", []) if u["email"] == email), None)
