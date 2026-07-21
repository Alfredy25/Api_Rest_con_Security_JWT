from fastapi import FastAPI, Depends
from course.alfredo.fastapi.jwtapi.config.db import engine, Base
import course.alfredo.fastapi.jwtapi.entities.user
from course.alfredo.fastapi.jwtapi.middlewares.security_middleware import security_middleware
from course.alfredo.fastapi.jwtapi.middlewares.timing_middleware import timing_middleware
from course.alfredo.fastapi.jwtapi.routers import users, auth
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/oauth/token/form")

Base.metadata.create_all(engine)

app.include_router(users.router, prefix="/users", tags=["users"], dependencies=[Depends(oauth2_scheme)])
app.include_router(auth.router, prefix="/oauth", tags=["oauth"])

app.middleware('http')(timing_middleware)
app.middleware('http')(security_middleware)

@app.get("/")
def read_root():
    return {"message": "Hello World"}