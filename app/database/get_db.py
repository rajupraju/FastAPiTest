from app.database.databas import SessionLocal,Async_SessionLocal


async def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        await db.close()
        print("db session iss closed", flush=True)


async def async_get_db():
    async with Async_SessionLocal() as db:
        yield db


