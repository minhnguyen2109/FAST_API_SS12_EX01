from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models import ProductModel
from schema import ProductUpdate


def update_product_service(product_id: int, product_update: ProductUpdate, db: Session):
    product = (
        db.query(ProductModel)
        .filter(ProductModel.id == product_id)
        .first()
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    product.name = product_update.name
    product.price = product_update.price

    db.commit()

    db.refresh(product)

    return product