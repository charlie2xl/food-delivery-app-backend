import uuid

class User():
    def __init__(self, name: str, email: str, password: str):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email
        self.password = password
        self.email_verified = False

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "password": self.password,
            "email_verified": self.email_verified
        }

class OTPVerification():
    def __init__(self, user_id: str, code: str):
        self.user_id = user_id
        self.code = code

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "code": self.code
        }

class category:
    def __init__(self, name: str):
        self.name = name
    
    def to_dict(self):
        return {
            "name": self.name
        }

class FoodItem():
    def __init__(self, name: str, description: str, price: float, category_id: str):
        self.name = name
        self.description = description
        self.price = price
        self.category_id = category_id
    
    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "category_id": self.category_id
        }

class Restaurant():
    def __init__(self, name: str):
        self.name = name
        self.profile_image = None
    
    def to_dict(self):
        return {

            "name": self.name,
            "profile_image": self.profile_image
        }

class Order():
    def __init__(self, user_id: str, food_item_ids: list):
        self.user_id = user_id
        self.food_item_ids = food_item_ids
        self.restaurant_id = None
    
    def to_dict(self):
        return {
            "user_id": self.user_id,
            "food_item_ids": self.food_item_ids,
            "restaurant_id": self.restaurant_id
        }