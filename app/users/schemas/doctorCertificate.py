from core.schemas.base import MSBaseSchema
from datetime import datetime

class createDoctorCertificate(MSBaseSchema):
    doctor_id : int
    certificate_id : int
    archived_dateTime: datetime