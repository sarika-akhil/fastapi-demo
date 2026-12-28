from fastapi import FastAPI
from models import product
app=FastAPI()

@app.get("/")
def greet():
    return "welcome to my world"

products=[
    product(id=1,name="phone",description="budget phone",price=10,quantity=2),
    product(id=2,name="laptop",description="gaming laptop",price=999,quantity=1),
    product(id=3,name="buds",description="noise cancellation",price=15,quantity=7)
    
    

]

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for product in products:
        if product.id==id:
            return product
    return "product not found"

@app.post("/product")
def add_product(product:product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id:int, product:product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return "product added sucessfully"
    return "no product found"


@app.delete("/product")
def delet_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            products.pop(i)
            return "product deleted sucessfully"
    return "no product found"