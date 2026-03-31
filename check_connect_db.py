import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

DATABASE_URL = "postgresql+asyncpg://username:password@localhost/dbname"

async def check_connection():
    """Проверка подключения"""
    try:
        engine = create_async_engine(DATABASE_URL, echo=True)
        
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT 1"))
            print("Подключение успешно")
            print(f"Результат запроса: {result.scalar()}")
        
        await engine.dispose()
        
    except Exception as e:
        print(f"Ошибка подключения: {e}")

if __name__ == "__main__":
    asyncio.run(check_connection())
