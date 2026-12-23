from fastapi import FastAPI
from models import product
app=FastAPI()

@app.get("/")
def greet():
    return "welcome to my world"

products=[
    product(1,"phone","budget phone",10,2),
    product(2,"laptop","gaming laptop",999,1),
    product(3,"buds","noise cancellation",15,7)
    
    

]

@app.get("/products")
def get_all_products():
    return products