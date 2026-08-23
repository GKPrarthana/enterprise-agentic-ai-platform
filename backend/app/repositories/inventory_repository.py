from sqlalchemy.orm import Session

from app.models.inventory import Inventory


def create(
    db: Session,
    inventory: Inventory,
) -> Inventory:
    db.add(inventory)
    db.commit()
    db.refresh(inventory)

    return inventory


def get_all(
    db: Session,
) -> list[Inventory]:
    return db.query(Inventory).all()


def get_by_id(
    db: Session,
    inventory_id: int,
) -> Inventory | None:
    return db.get(Inventory, inventory_id)


def get_by_product_and_warehouse(
    db: Session,
    product_id: int,
    warehouse_id: int,
) -> Inventory | None:
    return (
        db.query(Inventory)
        .filter(
            Inventory.product_id == product_id,
            Inventory.warehouse_id == warehouse_id,
        )
        .first()
    )


def update(
    db: Session,
    inventory: Inventory,
    update_data: dict,
) -> Inventory:
    for field, value in update_data.items():
        setattr(inventory, field, value)

    db.commit()
    db.refresh(inventory)

    return inventory