from pydantic import BaseModel, EmailStr

class LogInRequest(BaseModel):
    email: EmailStr
    password: str

class TokenDto(BaseModel):
    access_token: str
    token_type: str = 'bearer'