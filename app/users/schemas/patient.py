from .user import UserCreate
from . import MSBaseSchema, MSTimestamp
from typing import Optional


class PatientCreate(UserCreate):
    job: str
    insurance_number: str

    class Config:
        from_attributes = True

class PatientUpdate(MSBaseSchema):
    job: Optional[str]
    insurance_number: Optional[str]

class PatientRead(PatientCreate):
    created_at: MSTimestamp
    updated_at: MSTimestamp