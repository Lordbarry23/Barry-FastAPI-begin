import json
import os
import math

CART_FILE = "cart.json"


def load_cart():
    if not os.path.exists(CART_FILE):
        return {}
    try:
        with open(CART_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_cart(cart):
    try:
        with open(CART_FILE, "w") as f:
            json.dump(cart, f, indent=4)
    except:
        raise Exception("Could not save cart")


def add_to_cart(product_id: int, qty: int, products: dict):
    cart = load_cart()

    if str(product_id) not in products:
        raise Exception("Product does not exist")

    if str(product_id) in cart:
        cart[str(product_id)]["qty"] += qty
    else:
        cart[str(product_id)] = {
            "name": products[str(product_id)]["name"],
            "price": products[str(product_id)]["price"],
            "qty": qty
        }

    save_cart(cart)
    return cart

def checkout(products: dict):
    cart = load_cart()
    if not cart:
        return {"message": "Cart is empty"}

    total = 0
    for item in cart.values():
        total += item["price"] * item["qty"]

    total = math.floor(total * 100) / 100  

    return {"cart": cart, "total": total}
