from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

from app.models.stock_movement import StockMovementType, StockAdjustmentType

class StockMovementCreate(BaseModel):
    inventory_id: int = Field(gt=0)
    movement_type: StockMovementType
    quantity: Decimal = Field(gt=0)
    adjustment_type: StockAdjustmentType | None = None
    reference: str | None = None


class StockMovementResponse(BaseModel):
    id: int
    inventory_id: int
    movement_type: StockMovementType
    quantity: Decimal
    adjustment_type: StockAdjustmentType | None
    reference: str | None
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }