from . import MSTimestamp
from typing import Optional, Annotated
from .user import UserCreate
from pydantic import Field
from app.common.Base import BaseTime


class AdminCreate(UserCreate):
    phone_number: Annotated[str, Field(pattern=r'^0\d{9}$')] # Annotated để thêm ràng buộc
    address: str
    class Config:
        from_attributes = True

class AdminRead(AdminCreate, BaseTime):
    pass

class AdminUpdate(AdminCreate):
    phone_number: Optional[str]
    address: Optional[str]