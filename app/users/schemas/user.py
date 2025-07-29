
from . import MSBaseSchema, MSTimestamp
from . import GenderEnum
from typing import Optional, Annotated
from app.common.Base import BaseTime
from pydantic import EmailStr, validator
from pydantic import Field

class UserBase(MSBaseSchema):
    name: str
    email: EmailStr
    gender: GenderEnum
    age: Optional[Annotated[int, Field(gt=0)]] = None

    @validator("gender", pre=True) # khai báo tiền xử lý trước khi ép kiểu GenderEnum
    def normalize_gender(cls, v):
        if isinstance(v, str):
            return v.strip().lower()
        return v

    class Config:
        from_attributes = True


class UserCreate(UserBase):
    password: str

class UserRead(UserBase, BaseTime):
    pass

class UserUpdate(MSBaseSchema):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    gender: Optional[GenderEnum] = None
    age: Optional[int] = None
    password: str