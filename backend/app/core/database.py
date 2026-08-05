from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from app.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=True)
# Connects MySQL DB
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
# Creates session for each request

class Base(DeclarativeBase):
    pass
# All db models will inherit from this

async def get_db():
    async with async_session() as session:
        yield session
# gives each request its own DB session