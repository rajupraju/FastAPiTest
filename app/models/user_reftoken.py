from app.database.databas import Base
from sqlalchemy import Column,Integer, primary_key,String,DateTime


def user_refrence_token(Base):
    __name__="user_refrence_token"
    id=Column(Integer,primary_key=True)
    REFRESH_TOKEN=Column(String)
    EXP_TIME=Column(DateTime)
    CREATED_TIME=Column(DateTime,default=DateTime.utcnow)
    
    