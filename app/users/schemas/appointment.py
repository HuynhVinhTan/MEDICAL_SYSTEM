from . import MSBaseSchema
from datetime import datetime
from core.common.constants import StatusAppointmentEnum as StatusEnum
from pydantic import validator

class AppointmentBase(MSBaseSchema):
    patient_id: int
    doctor_id: int

    class Config:
        from_attributes = True



class CreateAppointment(AppointmentBase):
    appointment_at: datetime

    class Config:
        from_attributes = True



class UpdateAppointmentStatus(AppointmentBase):
    note: str
    status: StatusEnum

    @validator("status", pre=True)
    def normalize_status(cls, v):
        if isinstance(v, str):
            return v.strip().lower()
        return v

    class Config:
        from_attributes = True