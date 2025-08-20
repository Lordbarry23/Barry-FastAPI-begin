from fastapi import FastAPI, HTTPException
import cart

app = FastAPI()


{
  "message": "Product added to cart",
  "cart": {
    "2": {"name": "Phone", "price": 120000, "qty": 3}
  }
}



products = {
    "1": {"name": "Laptop", "price": 250000},
    "2": {"name": "Phone", "price": 120000},
    "3": {"name": "Headphones", "price": 15000},
    "4": {"name": "Book", "price": 3000}
}


@app.get("/products/")
def get_products():
    return products

@app.post("/cart/add")
def add_cart(product_id: int, qty: int):
    try:
        updated_cart = cart.add_to_cart(product_id, qty, products)
        return {"message": "Product added to cart", "cart": updated_cart}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/cart/checkout")
def checkout_cart():
    return cart.checkout(products)
