from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.product import ProductCreate, ProductResponse
from app.services.product_service import (
    create_product as create_product_service,
    get_product as get_product_service,
    get_products as get_products_service,
)


router = APIRouter(
    prefix="/api/v1/products",
    tags=["Products"],
)


# 1. POST - Create a product
@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
):
    return create_product_service(db, product_data)


# 2. GET - Get all products
@router.get(
    "",
    response_model=list[ProductResponse],
)
def get_products(
    db: Session = Depends(get_db),
):
    return get_products_service(db)


# 3. GET - Get one product by ID
@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    product = get_product_service(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return product