from fastapi import Request, APIRouter, Depends,Response
from app.utils.template import template
from app.core.Auth.get_current_user import auth_middleware
from app.database.get_db import get_db
from app.models.user import user



profileRouter= APIRouter()

@profileRouter.get("/profile")
def profile(req:Request,db=Depends(get_db)):
    record=db.query(user).filter(user.id==req.state.user_id).first()
    return template.TemplateResponse("/other_pages/profile_page.html",{"request":req,"rec":record})