from datetime import datetime
from typing import Optional

from core.schemas.base import MSBaseSchema


class ScheduleGeneral(MSBaseSchema):
    start_time: datetime
    end_time: datetime


class ScheduleDoctorCreate(ScheduleGeneral):
    doctor_id: int
    note: Optional[str] = None
