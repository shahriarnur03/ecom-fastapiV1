from fastapi import APIRouter

from src.api.routers.cart_router import router as cart_router
from src.api.routers.product_router import router as product_router
from src.api.routers.user_router import router as user_router


api_router = APIRouter(prefix="/api/v1")

api_router.include_router(user_router)
api_router.include_router(product_router)
api_router.include_router(cart_router)
