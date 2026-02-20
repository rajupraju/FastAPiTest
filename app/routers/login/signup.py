from fastapi import Request, Response, APIRouter, Depends
from fastapi import Form
from app.models.user import user_validation, user
from pydantic import ValidationError
from fastapi.responses import JSONResponse,HTMLResponse
from app.database.get_db import get_db
from app.utils.template import template
from app.utils.pass_hashing import hash_password


signupRouter = APIRouter()

@signupRouter.post("/signup",response_class=HTMLResponse)
async def signup(
    request:Request,
    Name= Form(...),   
    Email= Form(...),
    Organization=Form(...),
    Password =Form(...),
    db=Depends(get_db)):

    try:
     user_data=user_validation(name=Name,email=Email,org=Organization,passw=Password)
    except ValidationError as e:
         print("validation failed")
         raw_messege= e.errors()[0]["msg"]
         print(raw_messege)
         clean_messege = raw_messege.replace("Value error, ","")
         print(clean_messege)
         return template.TemplateResponse(
            "signin.html",
            {
                "request": request,
                "error": clean_messege, # full validation errors
                "message":"user not registered"
                   
            }
        )
   
    record=db.query(user).filter(user.email==user_data.email).first()
    if not record:
       hashed_password=hash_password(user_data.passw)
       record1 =user(name=user_data.name,email=user_data.email,org=user_data.org,passw=hashed_password)
       print(record1.name)
       db.add(record1)
       db.commit()
       return template.TemplateResponse(
            "/login_pages/signin.html",
            {
                "request": request,
                "message":"user  registered"
                   
            }
        )
    else:
       return template.TemplateResponse(
            "/login_pages/signin.html",
            {
                "request": request,
                "error": clean_messege, # full validation errors
                "message":"user already registered"
                   
            }
        )
    


