
from fastapi import FastAPI

app = FastAPI(title="Product Service")

products = [
    {"id": 1, "name": "Laptop", "price": 65000},
    {"id": 2, "name": "Keyboard", "price": 1500},
    {"id": 3, "name": "Mouse", "price": 800}
]

@app.get("/health")
def health():
    return {"status": "healthy", "service": "product-service"}

@app.get("/products")
def get_products():
    return products

@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"error": "Product not found"}
