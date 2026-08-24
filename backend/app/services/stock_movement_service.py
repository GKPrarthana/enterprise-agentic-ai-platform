from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.stock_movement import (
    StockAdjustmentType,
    StockMovement,
    StockMovementType,
)
from app.repositories.inventory_repository import get_by_id as get_inventory_by_id
from app.repositories.stock_movement_repository import (
    create as create_stock_movement_record,
    get_all as get_all_stock_movements,
    get_by_id as get_stock_movement_by_id,
)
from app.schemas.stock_movement import StockMovementCreate


def create_stock_movement(
    db: Session,
    movement_data: StockMovementCreate,
) -> StockMovement:
    inventory = get_inventory_by_id(
        db,
        movement_data.inventory_id,
    )

    if inventory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found",
        )

    if movement_data.movement_type in {
        StockMovementType.SALE,
        StockMovementType.TRANSFER_OUT,
    }:
        if inventory.quantity < movement_data.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient inventory",
            )

        inventory.quantity -= movement_data.quantity

    elif movement_data.movement_type in {
        StockMovementType.RECEIPT,
        StockMovementType.TRANSFER_IN,
    }:
        inventory.quantity += movement_data.quantity

    elif movement_data.movement_type == StockMovementType.ADJUSTMENT:
        if movement_data.adjustment_type is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Adjustment type is required for adjustment movements",
            )

        if movement_data.adjustment_type == StockAdjustmentType.INCREASE:
            inventory.quantity += movement_data.quantity

        elif movement_data.adjustment_type == StockAdjustmentType.DECREASE:
            if inventory.quantity < movement_data.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient inventory for adjustment",
                )

            inventory.quantity -= movement_data.quantity

    movement = StockMovement(
        inventory_id=movement_data.inventory_id,
        movement_type=movement_data.movement_type,
        quantity=movement_data.quantity,
        adjustment_type=movement_data.adjustment_type,
        reference=movement_data.reference,
    )

    create_stock_movement_record(db, movement)

    db.commit()
    db.refresh(movement)

    return movement


def get_stock_movements(
    db: Session,
) -> list[StockMovement]:
    return get_all_stock_movements(db)


def get_stock_movement(
    db: Session,
    movement_id: int,
) -> StockMovement | None:
    return get_stock_movement_by_id(db, movement_id)