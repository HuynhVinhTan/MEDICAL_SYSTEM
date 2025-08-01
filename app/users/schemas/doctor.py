from typing import Optional

from core.schemas.base import MSBaseSchema, MSTimestamp
from .user import UserCreate


class DoctorBase(MSBaseSchema):
    pass


class DoctorCreate(UserCreate):
    specialization: str
    graduated_at: str


class DoctorRead(DoctorBase):
    created_at: MSTimestamp
    updated_at: MSTimestamp


class DoctorUpdate(DoctorBase):
    specialization: Optional[str] = None
    graduated_at: Optional[str] = None
