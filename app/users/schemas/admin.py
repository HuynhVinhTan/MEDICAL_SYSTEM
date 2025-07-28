from . import MSTimestamp
from typing import Optional
from .user import UserCreate


class AdminCreate(UserCreate):
    phone_number: str
    address: str
    class Config:
        from_attributes = True

class AdminRead(AdminCreate):
    created_at: MSTimestamp
    updated_at: MSTimestamp

class AdminUpdate(AdminCreate):
    phone_number: Optional[str]
    address: Optional[str]