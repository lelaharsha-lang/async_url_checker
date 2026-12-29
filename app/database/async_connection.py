from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

db_url = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password="Harsha@123",
    host="localhost",
    port=5432,
    database="Backend_Learing",
)
engine = create_async_engine(db_url, echo=True)

asyncSessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)


async def get_session():
    async with asyncSessionLocal() as session:
        yield session
