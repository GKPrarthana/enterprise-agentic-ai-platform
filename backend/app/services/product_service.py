from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.product import Product
from app.repositories.product_repository import (
    create as create_product_record,
    get_all as get_all_products,
    get_by_id as get_product_by_id,
    update as update_product_record,
    deactivate as deactivate_product_record,
)
from app.schemas.product import ProductCreate, ProductUpdate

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

    try:
        return create_product_record(db, product)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Product with SKU '{product_data.sku}' already exists",
        )


def get_products(
    db: Session,
) -> list[Product]:
    return get_all_products(db)


def get_product(
    db: Session,
    product_id: int,
) -> Product | None:
    return get_product_by_id(db, product_id)


def update_product(
    db: Session,
    product: Product,
    update_data: ProductUpdate,
) -> Product:
    changes = update_data.model_dump(exclude_unset=True)

    if not changes:
        return product

    return update_product_record(db, product, changes)


def deactivate_product(
    db: Session,
    product: Product,
) -> Product:
    return deactivate_product_record(db, product)