from sqlalchemy.orm import Session
from fastapi.params import Depends

from course.alfredo.fastapi.jwtapi.config.db import SessionLocal
from course.alfredo.fastapi.jwtapi.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from course.alfredo.fastapi.jwtapi.serivces.user_service import UserService
from course.alfredo.fastapi.jwtapi.serivces.user_service_impl import UserServiceImpl

"""di significa inyección de dependencias"""

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_service(db: Session = Depends(get_db)) -> UserService:
    return UserServiceImpl(SQLAlchemyUserRepository(db),db=db)

