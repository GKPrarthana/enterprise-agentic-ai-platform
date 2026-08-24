from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.stock_movement import (
    StockMovementCreate,
    StockMovementResponse,
)
from app.services.stock_movement_service import (
    create_stock_movement as create_stock_movement_service,
    get_stock_movement as get_stock_movement_service,
    get_stock_movements as get_stock_movements_service,
)


router = APIRouter(
    prefix="/api/v1/stock-movements",
    tags=["Stock Movements"],
)


@router.post(
    "",
    response_model=StockMovementResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_stock_movement(
    movement_data: StockMovementCreate,
    db: Session = Depends(get_db),
):
    return create_stock_movement_service(db, movement_data)


@router.get(
    "",
    response_model=list[StockMovementResponse],
)
def get_stock_movements(
    db: Session = Depends(get_db),
):
    return get_stock_movements_service(db)


@router.get(
    "/{movement_id}",
    response_model=StockMovementResponse,
)
def get_stock_movement(
    movement_id: int,
    db: Session = Depends(get_db),
):
    movement = get_stock_movement_service(db, movement_id)

    if movement is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Stock movement not found",
        )

    return movement