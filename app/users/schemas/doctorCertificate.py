from datetime import datetime

from core.schemas.base import MSBaseSchema


class createDoctorCertificate(MSBaseSchema):
    doctor_id: int
    certificate_id: int
    archived_dateTime: datetime
