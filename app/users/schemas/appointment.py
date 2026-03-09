from datetime import datetime

from pydantic import validator

from core.common.constants import StatusAppointmentEnum as StatusEnum
from . import MSBaseSchema


class CreateAppointment(MSBaseSchema):
    patient_id: int
    doctor_id: int
    appointment_at: datetime
    status: StatusEnum = StatusEnum.PENDING

    @validator("status", pre=True)
    def normalize_gender(cls, v):
        if isinstance(v, str):
            return v.strip().lower()
        return v

    class Config:
        from_attributes = True
