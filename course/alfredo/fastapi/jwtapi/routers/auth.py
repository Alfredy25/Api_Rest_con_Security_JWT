

from fastapi import APIRouter, HTTPException, status
from fastapi.params import Depends

from course.alfredo.fastapi.jwtapi.dependencies.di import get_repository
from course.alfredo.fastapi.jwtapi.repositories.user_repository import UserRepository
from course.alfredo.fastapi.jwtapi.schemas.auth import TokenDto, LogInRequest
from course.alfredo.fastapi.jwtapi.security.jwt import create_access_token
from course.alfredo.fastapi.jwtapi.security.passwords import verify_password
from course.alfredo.fastapi.jwtapi.serivces.user_service import UserService

router = APIRouter()

@router.post("/token", response_model=TokenDto)
def login(data: LogInRequest, repository: UserRepository = Depends(get_repository)):
    user = repository.find_by_email(str(data.email))
    if not user or not verify_password(data.password, str(user.password)):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Credenciales invalidas")
    token = create_access_token(subject=str(user.id))
    return TokenDto(access_token=token)
