from datetime import datetime, timezone, timedelta
from jose import jwt
from course.alfredo.fastapi.jwtapi.config.settings import settings


def create_access_token(subject: str):
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXP_MINUTES)
    payload = {'sub': subject, 'exp': expire}
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return token

