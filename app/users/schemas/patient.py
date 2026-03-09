from .user import UserCreate
from . import MSBaseSchema, MSTimestamp
from typing import Optional

from app.common.Base import BaseTime


class PatientCreate(UserCreate):
    job: str
    insurance_number: str

    class Config:
        from_attributes = True

class PatientUpdate(MSBaseSchema):
    job: Optional[str]
    insurance_number: Optional[str]

class PatientRead(PatientCreate, BaseTime):
    pass