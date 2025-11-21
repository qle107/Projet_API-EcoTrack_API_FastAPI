from fastapi import APIRouter
from app.api.routers import auth, users, zones, indicators, stats

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(zones.router)
api_router.include_router(indicators.router)
api_router.include_router(stats.router)