from fastapi import FastAPI,Depends
import database_model
from database import engine,session
from models import product
from sqlalchemy.orm import Session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

print(database_model.Base.metadata.tables.keys())


@app.get("/")
def greet():
    return "welcome to my world"

products=[
    product(id=1,name="phone",description="budget phone",price=10,quantity=2),
    product(id=2,name="laptop",description="gaming laptop",price=999,quantity=1),
    product(id=3,name="buds",description="noise cancellation",price=15,quantity=7)
    
]

def get_db():
    db=session()
    yield db
    try:
        yield db
    finally:
        db.close()


def init_db():
    db=session()
    count=db.query(database_model.Product).count()

    if count == 0:
      
      for product in products:

        db.add(database_model.Product(**product.model_dump()))
      db.commit()
      db.close()
init_db()

@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
    #db=session()
    #db.query()
    db_prodcuts=db.query(database_model.Product).all()
    return db_prodcuts

@app.get("/product/{id}")
def get_product_by_id(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
       #if product.id==id:
        #   return product
    if db_product:
        return db_product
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