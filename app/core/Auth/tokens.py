from datetime import datetime, timedelta
from jose import jwt
import hashlib
import os

access_tocken_secret=os.getenv("ACCESS_TOKEN_SECRET")
refresh_tocken_secret=os.getenv("REFRESH_TOKEN_SECRET")
algorithmss =os.getenv("ALGORITHM")

def create_access_token(user_id:str):
    print("access_token_sample="+access_tocken_secret)
    payload={"user_id":user_id,"exp":datetime.utcnow()+timedelta(minutes=10)}
    return jwt.encode(payload,access_tocken_secret,algorithm=algorithmss)

def create_refresh_token(user_id:str):
    payload={"user_id":user_id, "exp":datetime.utcnow()+timedelta(days=2)}
    return jwt.encode(payload,refresh_tocken_secret,algorithm=algorithmss)

def hash_token(token:str):
    return hashlib.sha256(token.encode()).hexdigest()

def decode_access_token(token:str):
    return jwt.decode(token,access_tocken_secret,algorithms=algorithmss)

def decode_refresh_token(token:str):
    return jwt.decode(token,refresh_tocken_secret,algorithms=algorithmss)
