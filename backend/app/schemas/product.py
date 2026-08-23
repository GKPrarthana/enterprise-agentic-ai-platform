from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

#I'm creating a brand-new product. Give me the required information
class ProductCreate(BaseModel):
    sku: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=1, max_length=150)
    description: str | None = None
    category: str = Field(min_length=1, max_length=100)
    unit_price: Decimal = Field(ge=0)
    cost_price: Decimal = Field(ge=0)

#I'm changing an existing product. Give me only the fields I want to change
class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    category: str | None = Field(default=None, min_length=1, max_length=100)
    unit_price: Decimal | None = Field(default=None, ge=0)
    cost_price: Decimal | None = Field(default=None, ge=0)
    is_active: bool | None = None


class ProductResponse(BaseModel):
    id: int
    sku: str
    name: str
    description: str | None
    category: str
    unit_price: Decimal
    cost_price: Decimal
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)