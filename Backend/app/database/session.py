from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings


# create database engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo = settings.DEBUG,
    pool_pre_ping = True
)

# create session factory
AsyncSessionLocal = async_sessionmaker(
    bind= engine,
    class_= AsyncSession,
    expire_on_commit= False
)


# database dependency
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session