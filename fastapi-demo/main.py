from fastapi import FastAPI
from models import Product

app = FastAPI()

products = [
    Product(id=1, name="Smartphone", description="Latest Android phone with 5G", price=699.99, quantity=50),
    Product(id=2, name="Gaming Laptop", description="High-performance laptop with RTX 4060", price=1299.99, quantity=25),
    Product(id=3, name="Wireless Headphones", description="Noise-canceling Bluetooth headphones", price=149.99, quantity=100),
    Product(id=4, name="Smart Watch", description="Fitness tracking smartwatch with GPS", price=249.99, quantity=75),
]

@app.get("/products")
def get_all_products():
    return products
