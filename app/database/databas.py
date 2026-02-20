from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.ext.asyncio import async_sessionmaker,create_async_engine
import os

DATABASE_URL=os.getenv('DATABASE_URL')
ASYNC_DATABASE_URL=os.getenv('ASYNC_DATABASE_URL')

engine= create_engine(DATABASE_URL)
async_engine=create_async_engine(ASYNC_DATABASE_URL)


SessionLocal =sessionmaker(bind=engine)
Async_SessionLocal=async_sessionmaker(bind=async_engine)

Base = declarative_base()

