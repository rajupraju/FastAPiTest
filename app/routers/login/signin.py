from fastapi import FastAPI, Request, APIRouter, Depends, logger,Response
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.utils.template import template
from fastapi.security import OAuth2PasswordRequestForm
from app.database.get_db import get_db
from app.utils.pass_hashing import verify_password
from app.models.user import user
from fastapi.responses import RedirectResponse
from app.core.Auth.tokens import create_access_token, create_refresh_token

signinRouter = APIRouter()


@signinRouter.get("/")
def signin(req: Request):
    return template.TemplateResponse("/login_pages/signin.html",{"request":req})

@signinRouter.post("/")
def signin(res:Response ,request:Request , form:OAuth2PasswordRequestForm=Depends() ,db=Depends(get_db)):
    #hashed_password=verify_password(form.password)
    record = db.query(user).filter(user.email==form.username).first()
    if not record or not verify_password(form.password, record.passw):
        logger.error(f"Login failed for username: {form.username} - Error Code: 401")
        return template.TemplateResponse("/login_pages/signin.html",
                                         {
                                            "request":request,
                                            "error":"Invalid UserName or Password",
                                            "username":form.username
                                         })
    access_tokens=create_access_token(record.id)
    print("main_access_token="+access_tokens)
    refresh_tokens=create_refresh_token(record.id)
    response = RedirectResponse(url="/index", status_code=302)
    response.set_cookie(
        key="access_token",
        value=access_tokens,
        httponly=True,
        secure=False,     # True in production (HTTPS)
        samesite="lax",
        max_age=900       # 15 minutes
    )

# Refresh token cookie
    response.set_cookie(
        key="refresh_token",
        value=refresh_tokens,
        httponly=True,
        secure=False,     # True in production (HTTPS)
        samesite="lax",
        max_age=604800    # 7 days
    )
    return response
    

    
