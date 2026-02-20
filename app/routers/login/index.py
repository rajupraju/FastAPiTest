from fastapi import Request, APIRouter
from app.utils.template import template


indexRouter= APIRouter()

@indexRouter.get("/index")
def index(req:Request):
    return template.TemplateResponse("/other_pages/index.html",{"request":req})

