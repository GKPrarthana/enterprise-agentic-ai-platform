from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.inventory import InventoryCreate, InventoryResponse, InventoryUpdate
from app.services.inventory_service import (
    create_inventory as create_inventory_service,
    get_inventory as get_inventory_service,
    get_inventory_records as get_inventory_records_service,
    update_inventory as update_inventory_service,
)


router = APIRouter(
    prefix="/api/v1/inventory",
    tags=["Inventory"],
)


@router.post(
    "",
    response_model=InventoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_inventory(
    inventory_data: InventoryCreate,
    db: Session = Depends(get_db),
):
    return create_inventory_service(db, inventory_data)


@router.get(
    "",
    response_model=list[InventoryResponse],
)
def get_inventory_records(
    db: Session = Depends(get_db),
):
    return get_inventory_records_service(db)


@router.get(
    "/{inventory_id}",
    response_model=InventoryResponse,
)
def get_inventory(
    inventory_id: int,
    db: Session = Depends(get_db),
):
    inventory = get_inventory_service(db, inventory_id)

    if inventory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found",
        )

    return inventory


@router.patch(
    "/{inventory_id}",
    response_model=InventoryResponse,
)
def update_inventory(
    inventory_id: int,
    update_data: InventoryUpdate,
    db: Session = Depends(get_db),
):
    inventory = get_inventory_service(db, inventory_id)

    if inventory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found",
        )

    return update_inventory_service(db, inventory, update_data)