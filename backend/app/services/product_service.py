from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate


def create_product(
    db: Session,
    product_data: ProductCreate,
) -> Product:
    product = Product(
        sku=product_data.sku,
        name=product_data.name,
        description=product_data.description,
        category=product_data.category,
        unit_price=product_data.unit_price,
        cost_price=product_data.cost_price,
    )

    db.add(product)

    try:
        db.commit()
        db.refresh(product)
    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Product with SKU '{product_data.sku}' already exists",
        )

    return product


def get_products(
    db: Session,
) -> list[Product]:
    return db.query(Product).all()


def get_product(
    db: Session,
    product_id: int,
) -> Product | None:
    return db.get(Product, product_id)