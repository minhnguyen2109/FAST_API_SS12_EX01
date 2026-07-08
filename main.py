from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from schema import ProductUpdate, ProductResponse
from service import update_product_service
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    return update_product_service(
        product_id,
        product_update,
        db
    )