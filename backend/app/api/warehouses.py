from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.warehouse import (
    WarehouseCreate,
    WarehouseResponse,
    WarehouseUpdate,
)
from app.services.warehouse_service import (
    create_warehouse as create_warehouse_service,
    deactivate_warehouse as deactivate_warehouse_service,
    get_warehouse as get_warehouse_service,
    get_warehouses as get_warehouses_service,
    update_warehouse as update_warehouse_service,
)


router = APIRouter(
    prefix="/api/v1/warehouses",
    tags=["Warehouses"],
)


@router.post(
    "",
    response_model=WarehouseResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_warehouse(
    warehouse_data: WarehouseCreate,
    db: Session = Depends(get_db),
):
    return create_warehouse_service(db, warehouse_data)


@router.get(
    "",
    response_model=list[WarehouseResponse],
)
def get_warehouses(
    db: Session = Depends(get_db),
):
    return get_warehouses_service(db)


@router.get(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
):
    warehouse = get_warehouse_service(db, warehouse_id)

    if warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Warehouse not found",
        )

    return warehouse


@router.patch(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
)
def update_warehouse(
    warehouse_id: int,
    update_data: WarehouseUpdate,
    db: Session = Depends(get_db),
):
    warehouse = get_warehouse_service(db, warehouse_id)

    if warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Warehouse not found",
        )

    return update_warehouse_service(db, warehouse, update_data)


@router.delete(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
)
def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
):
    warehouse = get_warehouse_service(db, warehouse_id)

    if warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Warehouse not found",
        )

    return deactivate_warehouse_service(db, warehouse)