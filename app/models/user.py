from sqlalchemy import Column , Integer, String
from app.database.databas import Base
from pydantic import BaseModel,validator,EmailStr
import re 
class user(Base):
    __tablename__='users'
    id     = Column(Integer,primary_key=True)
    name   = Column(String)
    email  = Column(String)
    org    = Column(String)
    passw  = Column(String)

class user_validation(BaseModel):
    print("validation Started")
    name :str
    email:EmailStr
    org  :str
    passw:str

    @validator('name')
    def name_not_empty(cls, v):
        
        if not v.strip():
            raise ValueError("Name Connot be empty")
        return v
    
    
    @validator('passw')
    def password_strong(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password must contain at least 1 uppercase letter')
        if not re.search(r'[a-z]', v):
            raise ValueError('Password must contain at least 1 lowercase letter')
        if not re.search(r'[0-9]', v):
            raise ValueError('Password must contain at least 1 number')
        return v