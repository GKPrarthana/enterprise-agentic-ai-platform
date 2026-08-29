from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.products import router as products_router
from app.api.warehouses import router as warehouses_router
from app.api.inventory import router as inventory_router
from app.api.stock_movements import router as stock_movements_router
from app.api.suppliers import router as suppliers_router

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Enterprise AI platform for forecasting, pricing, and supply-chain intelligence.",
)

app.include_router(health_router)
app.include_router(products_router)
app.include_router(warehouses_router)
app.include_router(inventory_router)
app.include_router(stock_movements_router)
app.include_router(suppliers_router)