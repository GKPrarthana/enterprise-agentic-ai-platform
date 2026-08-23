from sqlalchemy.orm import Session

from app.models.product import Product


def create(
    db: Session,
    product: Product,
) -> Product:
    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def get_all(
    db: Session,
) -> list[Product]:
    return db.query(Product).all()


def get_by_id(
    db: Session,
    product_id: int,
) -> Product | None:
    return db.get(Product, product_id)

def update(
    db: Session,
    product: Product,
    update_data: dict,
) -> Product:
    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product

def deactivate(
    db: Session,
    product: Product,
) -> Product:
    product.is_active = False

    db.commit()
    db.refresh(product)

    return product