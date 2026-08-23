from sqlalchemy.orm import Session

from app.models.warehouse import Warehouse


def create(
    db: Session,
    warehouse: Warehouse,
) -> Warehouse:
    db.add(warehouse)
    db.commit()
    db.refresh(warehouse)

    return warehouse


def get_all(
    db: Session,
) -> list[Warehouse]:
    return db.query(Warehouse).all()


def get_by_id(
    db: Session,
    warehouse_id: int,
) -> Warehouse | None:
    return db.get(Warehouse, warehouse_id)


def update(
    db: Session,
    warehouse: Warehouse,
    update_data: dict,
) -> Warehouse:
    for field, value in update_data.items():
        setattr(warehouse, field, value)

    db.commit()
    db.refresh(warehouse)

    return warehouse


def deactivate(
    db: Session,
    warehouse: Warehouse,
) -> Warehouse:
    warehouse.is_active = False

    db.commit()
    db.refresh(warehouse)

    return warehouse