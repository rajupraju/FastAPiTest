from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.routers.login.signin import signinRouter
from app.routers.login.signup import signupRouter
from app.routers.login.index import indexRouter
from app.api.websocket import routerWebsocket
from app.routers.others.profile_page import profileRouter
from app.database.databas import Base, engine
from app.models.user import user
from app.core.Auth.get_current_user import auth_middleware

app = FastAPI()
# .mount-->“Attach a folder or sub-application to a specific URL path.”
app.mount("/static",StaticFiles(directory='app/static'),name = "static")

app.include_router(signinRouter, prefix="/signin")
app.include_router(signupRouter)
app.include_router(indexRouter)
app.include_router(profileRouter)
app.include_router(routerWebsocket)
app.middleware("http")(auth_middleware)


Base.metadata.create_all(bind=engine)


