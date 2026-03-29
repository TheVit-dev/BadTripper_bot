from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, Integer, String, BigInteger, Boolean, DateTime, Float, ForeignKey, func
from backend.config import DATABASE_URL



engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

class User_bd(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    ident = Column(BigInteger, unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    model_bike = Column(String(100))
    is_active = Column(Boolean, default=True)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


class Coordinat_bd(Base):
    __tablename__ = "users_geo"
    id = Column(Integer, primary_key=True)
    user_ident = Column(BigInteger, ForeignKey('users.ident', ondelete='CASCADE'), unique=True, nullable=False)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)