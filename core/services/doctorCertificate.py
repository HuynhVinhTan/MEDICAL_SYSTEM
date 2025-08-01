from sqlalchemy.ext.asyncio import AsyncSession

from app.users.schemas.doctorCertificate import createDoctorCertificate as doctorCertificateSchema
from core.models.certificate import DoctorCertificate
from core.services.query import verifier


async def createDoctorCertificate(certificate: doctorCertificateSchema, db: AsyncSession):
    db_verifier = verifier(db)
    await db_verifier.DoctorCertificate(certificate)
    new_doctor_certificate = DoctorCertificate(
        doctor_id=certificate.doctor_id,
        certificate_id=certificate.certificate_id,
        archived_dateTime=certificate.archived_dateTime,
    )
    db.add(new_doctor_certificate)
    await db.commit()
    await db.refresh(new_doctor_certificate)
    return new_doctor_certificate
