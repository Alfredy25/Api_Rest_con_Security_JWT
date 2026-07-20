from fastapi import FastAPI

from course.alfredo.fastapi.jwtapi.config.db import engine, Base
import course.alfredo.fastapi.jwtapi.entities.user

app = FastAPI()

Base.metadata.create_all(engine)

@app.get("/")
def read_root():
    return {"message": "Hello World"}