from . import MSTimestamp, MSBaseSchema
from typing import Optional
from .user import UserCreate


class AdminCreate(UserCreate):
    phone_number: str
    address: str

class AdminRead(AdminCreate):
    created_at: MSTimestamp
    updated_at: MSTimestamp

class AdminUpdate():
    phone_number: Optional[str]
    address: Optional[str]