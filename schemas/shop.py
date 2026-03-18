from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from enum import Enum




class ShopStatus(Enum):
    pending = "pending"
    active = "active"
    suspended = "suspended"
    blocked = "blocked"
    deactivated = "deactivated"




class ShopCreateSchema(BaseModel):
    name: str
    description: str | None = Field(default=None, max_length=2000)
    email: EmailStr | None = None


class ShopUpdateSchema(BaseModel):
    name: str | None = None
    description: str | None = None
    email: EmailStr | None = None
    status: ShopStatus | None = None



