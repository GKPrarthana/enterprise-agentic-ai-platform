from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Enterprise AI platform for forecasting, pricing, and supply-chain intelligence.",
)


# @app.get("/health")
# def health_check():
#     return {
#         "status": "healthy",
#         "service": settings.app_name,
#         "version": settings.app_version,
#         "environment": settings.app_env,
#         "developer": settings.developer_name,
#     }

app.include_router(health_router)
