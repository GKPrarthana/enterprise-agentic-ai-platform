from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.repositories.inventory_repository import (
    create as create_inventory_record,
    get_all as get_all_inventory,
    get_by_id as get_inventory_by_id,
    get_by_product_and_warehouse,
    get_low_stock,
    get_by_warehouse as get_inventory_by_warehouse_record,
    get_by_product as get_inventory_by_product_record,
    check_availability,
    update as update_inventory_record,
)
from app.repositories.product_repository import get_by_id as get_product_by_id
from app.repositories.warehouse_repository import get_by_id as get_warehouse_by_id
from app.schemas.inventory import InventoryCreate, InventoryUpdate


def create_inventory(
    db: Session,
    inventory_data: InventoryCreate,
) -> Inventory:
    product = get_product_by_id(db, inventory_data.product_id)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    if not product.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product is inactive",
        )

    warehouse = get_warehouse_by_id(db, inventory_data.warehouse_id)

    if warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Warehouse not found",
        )

    if not warehouse.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Warehouse is inactive",
        )

    existing_inventory = get_by_product_and_warehouse(
        db,
        inventory_data.product_id,
        inventory_data.warehouse_id,
    )

    if existing_inventory is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Inventory already exists for this product and warehouse",
        )

    inventory = Inventory(
        product_id=inventory_data.product_id,
        warehouse_id=inventory_data.warehouse_id,
        quantity=inventory_data.quantity,
        reorder_level=inventory_data.reorder_level,
    )

    try:
        return create_inventory_record(db, inventory)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Inventory already exists for this product and warehouse",
        )


def get_inventory_records(
    db: Session,
) -> list[Inventory]:
    return get_all_inventory(db)


def get_inventory(
    db: Session,
    inventory_id: int,
) -> Inventory | None:
    return get_inventory_by_id(db, inventory_id)

def check_inventory_availability(
    db: Session,
    product_id: int,
    warehouse_id: int,
    requested_quantity: Decimal,
) -> tuple[Inventory | None, bool]:
    inventory = check_availability(
        db,
        product_id,
        warehouse_id,
    )

    if inventory is None:
        return None, False

    return inventory, inventory.quantity >= requested_quantity

def update_inventory(
    db: Session,
    inventory: Inventory,
    update_data: InventoryUpdate,
) -> Inventory:
    changes = update_data.model_dump(exclude_unset=True)

    if not changes:
        return inventory

    return update_inventory_record(db, inventory, changes)

def get_low_stock_inventory(
    db: Session,
) -> list[Inventory]:
    return get_low_stock(db)

def get_inventory_by_warehouse(
    db: Session,
    warehouse_id: int,
) -> list[Inventory]:
    return get_inventory_by_warehouse_record(
        db,
        warehouse_id,
    )

def get_inventory_by_product(
    db: Session,
    product_id: int,
) -> list[Inventory]:
    return get_inventory_by_product_record(
        db,
        product_id,
    )