import asyncio
from sqlalchemy import text
from app.db.session import AsyncSessionLocal

async def test_table():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
        tables = result.fetchall()
        print(tables)

asyncio.run(test_table())
