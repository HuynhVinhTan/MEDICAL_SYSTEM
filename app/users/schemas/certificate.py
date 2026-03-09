from core.schemas.base import MSBaseSchema


class createCertificates(MSBaseSchema):
    name: str
    certificate_code: str