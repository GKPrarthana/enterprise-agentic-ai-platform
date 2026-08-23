from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.warehouse import Warehouse
from app.repositories.warehouse_repository import (
    create as create_warehouse_record,
    deactivate as deactivate_warehouse_record,
    get_all as get_all_warehouses,
    get_by_id as get_warehouse_by_id,
    update as update_warehouse_record,
)
from app.schemas.warehouse import WarehouseCreate, WarehouseUpdate


def create_warehouse(
    db: Session,
    warehouse_data: WarehouseCreate,
) -> Warehouse:
    warehouse = Warehouse(
        code=warehouse_data.code,
        name=warehouse_data.name,
        location=warehouse_data.location,
    )

    try:
        return create_warehouse_record(db, warehouse)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Warehouse with code '{warehouse_data.code}' already exists",
        )


def get_warehouses(
    db: Session,
) -> list[Warehouse]:
    return get_all_warehouses(db)


def get_warehouse(
    db: Session,
    warehouse_id: int,
) -> Warehouse | None:
    return get_warehouse_by_id(db, warehouse_id)


def update_warehouse(
    db: Session,
    warehouse: Warehouse,
    update_data: WarehouseUpdate,
) -> Warehouse:
    changes = update_data.model_dump(exclude_unset=True)

    if not changes:
        return warehouse

    return update_warehouse_record(db, warehouse, changes)


def deactivate_warehouse(
    db: Session,
    warehouse: Warehouse,
) -> Warehouse:
    return deactivate_warehouse_record(db, warehouse)