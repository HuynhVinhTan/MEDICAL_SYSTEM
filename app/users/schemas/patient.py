from typing import Optional

from core.schemas.base import MSBaseSchema, MSTimestamp
from .user import UserCreate


class PatientBase(MSBaseSchema):
    pass


class PatientCreate(UserCreate):
    job: str
    insurance_number: str


class PatientUpdate(PatientBase):
    job: Optional[str] = None
    insurance_number: Optional[str] = None


class PatientRead(PatientBase):
    created_at: MSTimestamp
    updated_at: MSTimestamp
