from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class InventoryCreate(BaseModel):
    product_id: int = Field(gt=0)
    warehouse_id: int = Field(gt=0)
    quantity: Decimal = Field(ge=0)
    reorder_level: Decimal = Field(ge=0)

class InventoryAvailabilityResponse(BaseModel):
    available: bool
    available_quantity: Decimal
    requested_quantity: Decimal

class InventoryUpdate(BaseModel):
    quantity: Decimal | None = Field(default=None, ge=0)
    reorder_level: Decimal | None = Field(default=None, ge=0)


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    warehouse_id: int
    quantity: Decimal
    reorder_level: Decimal
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True,
    }

#no inventorydelete schema for our own safety