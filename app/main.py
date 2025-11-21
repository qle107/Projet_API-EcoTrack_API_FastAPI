from fastapi import FastAPI
from app.api.routers import auth, users, indicators, zones, stats, ingest
from app.db.base import Base
from app.db.session import engine

app = FastAPI(title="EcoTrack API")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(indicators.router, prefix="/indicators", tags=["indicators"])
app.include_router(zones.router, prefix="/zones", tags=["zones"])
app.include_router(stats.router, prefix="/stats", tags=["stats"])
app.include_router(ingest.router, prefix="/ingest", tags=["ingest"])
