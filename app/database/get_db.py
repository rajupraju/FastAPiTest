from app.database.databas import SessionLocal,Async_SessionLocal


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        print("db session iss closed", flush=True)


def async_get_db():
    db=Async_SessionLocal()
    try:
        yield db
    finally:
        db.close()
        print("db session iss closed", flush=True)


