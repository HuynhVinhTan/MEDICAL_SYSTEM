from app.users.schemas.certificate import createCertificates as certificateSchema
from sqlalchemy.ext.asyncio import AsyncSession
from core.models.certificate import Certificate


async def createCertificate(certificate: certificateSchema, db: AsyncSession):
    new_certificate = Certificate(
        certificate_name=certificate.name,
        certificate_code=certificate.certificate_code,
    )
    db.add(new_certificate)
    await db.commit()
    await db.refresh(new_certificate)
    return new_certificate
