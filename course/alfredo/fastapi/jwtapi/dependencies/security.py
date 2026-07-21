from fastapi import Request
from course.alfredo.fastapi.jwtapi.entities.user import User


def get_current_user(request: Request) -> User:
    user: User = request.state.user
    return user
