from sqlalchemy.orm import Session

from app.models.supplier import Supplier


def create(
    db: Session,
    supplier: Supplier,
) -> Supplier:
    db.add(supplier)
    db.commit()
    db.refresh(supplier)

    return supplier


def get_all(
    db: Session,
) -> list[Supplier]:
    return db.query(Supplier).all()


def get_by_id(
    db: Session,
    supplier_id: int,
) -> Supplier | None:
    return (
        db.query(Supplier)
        .filter(Supplier.id == supplier_id)
        .first()
    )


def update(
    db: Session,
    supplier: Supplier,
    changes: dict,
) -> Supplier:
    for field, value in changes.items():
        setattr(supplier, field, value)

    db.commit()
    db.refresh(supplier)

    return supplier