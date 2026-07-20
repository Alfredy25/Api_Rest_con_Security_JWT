from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status

from course.alfredo.fastapi.jwtapi.config.settings import settings
from course.alfredo.fastapi.jwtapi.dependencies.di import get_repository
from course.alfredo.fastapi.jwtapi.entities.user import User
from course.alfredo.fastapi.jwtapi.repositories.user_repository import UserRepository
from jose import jwt, JWTError

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/oauth/token/form")

def get_current_user(repo: UserRepository = Depends(get_repository),
                     token: str = Depends(oauth2_scheme)) -> User:

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        user_id = int(payload.get("sub"))
    except (JWTError, TypeError, ValueError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalido!")

    user = repo.find_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Token invalido!')

    return user
