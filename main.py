
from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 45000},
    {"id": 2, "name": "Mobile", "price": 15000},
    {"id": 3, "name": "Headphones", "price": 2000}
]

orders = []

# View all products
@app.get("/products")
def get_products():
    return products

# Search products
@app.get("/products/search")
def search_products(name: str):
    return [p for p in products if name.lower() in p["name"].lower()]

# Add new product
@app.post("/products")
def add_product(product: dict):
    product["id"] = len(products) + 1
    products.append(product)
    return {"message": "Product added successfully", "product": product}

# Place order
@app.post("/orders/{product_id}")
def place_order(product_id: int):
    for p in products:
        if p["id"] == product_id:
            order = {
                "order_id": len(orders) + 1,
                "product": p
            }
            orders.append(order)
            return {"message": "Order placed successfully", "order": order}
    return {"message": "Product not found"}

# View orders
@app.get("/orders")
def get_orders():
    return orders

# Cancel order
@app.delete("/orders/{order_id}")
def cancel_order(order_id: int):
    for order in orders:
        if order["order_id"] == order_id:
            orders.remove(order)
            return {"message": "Order cancelled successfully"}
    return {"message": "Order not found"}
