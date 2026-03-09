from .user import UserCreate
from . import MSTimestamp
from typing import Optional
from app.common.Base import BaseTime


class DoctorCreate(UserCreate):
    specialization: str
    graduated_at: str
    class Config:
        from_attributes = True

class DoctorRead(DoctorCreate, BaseTime):
    pass

class DoctorUpdate(DoctorCreate):
    specialization: Optional[str]
    graduated_at: Optional[str]