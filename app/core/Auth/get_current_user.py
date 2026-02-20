from fastapi import Request,HTTPException,Response
from jose import jwt,JWTError,ExpiredSignatureError
from app.core.Auth.Authenticate import authenticate
from fastapi.responses import JSONResponse

public_paths = [
    "/signin",
    "/docs",
    "/openapi.json",
    "/favicon.ico",
    "/static",
    "/signup"
]

async def auth_middleware(req:Request,call_next):
    access_token=req.cookies.get("access_token")
    refresh_token=req.cookies.get("refresh_token")

    if any (req.url.path.startswith(path) for path in public_paths):
        return await call_next(req)

    user_id, new_access_token= authenticate(access_token,refresh_token)

    if not user_id:
        return JSONResponse(
            status_code=401,
            content={"detail": "Authentication Required"}
        )
    
    req.state.user_id=user_id

    response= await call_next(req)

    if new_access_token:
        response.set_cookie(
        key="access_token",
        value=new_access_token,
        httponly=True,
        secure=False,     # True in production (HTTPS)
        samesite="lax",
        max_age=900       # 15 minutes
        )

    return response

    
   