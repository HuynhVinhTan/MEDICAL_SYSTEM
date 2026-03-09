from core.schemas.base import MSBaseSchema, MSTimestamp
from datetime import datetime, timezone


class createCertificates(MSBaseSchema):
    name: str
    certificate_code: str