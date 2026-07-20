from fastapi import FastAPI

from course.alfredo.fastapi.jwtapi.config.db import engine, Base
import course.alfredo.fastapi.jwtapi.entities.user
from course.alfredo.fastapi.jwtapi.routers import users

app = FastAPI()

Base.metadata.create_all(engine)

app.include_router(users.router, prefix="/users", tags=["users"])

@app.get("/")
def read_root():
    return {"message": "Hello World"}