from pydantic import BaseModel, EmailStr, field_validator, ValidationError, ConfigDict
from typing import Optional
from datetime import datetime
import re



class LoginRequestSchema(BaseModel):
    email: str
    password: str


class TokenSchema(BaseModel):
    access_token: str
    token_type: str


class UserCreateSchema(BaseModel):
    email: EmailStr
    password: str 
    fullname: Optional[str] = None


    @field_validator("email", mode="before")
    @classmethod
    def validate_email(cls, email):
        regexp_email = r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"

        if (re.match(regexp_email, email) is None):
            raise ValueError(f"Неверный адрес электронной почты!")
        return email
    

    @field_validator("password", mode="before")
    @classmethod
    def validate_password(cls, password):
        regexp_pass = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$'

        if (len(password) < 8):
            raise ValueError("Пароль должен содержать минимум 8 символов.")
        if (re.match(regexp_pass, password)):
            raise ValueError("Пароль должен содержать символы в обоих регистрах.")
        return password
    
    model_config = ConfigDict(from_attributes=True)



class UserResponseSchema(BaseModel):
    id: int
    email: str
    fullname: Optional[str] = None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

