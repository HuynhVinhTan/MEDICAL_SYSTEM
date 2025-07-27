from core.models.certificate import DoctorCertificate
from app.users.schemas.doctorCertificate import createDoctorCertificate as doctorCertificateSchema
from core.services.query import verify_DoctorCertificate
from sqlalchemy.ext.asyncio import AsyncSession

async def createDoctorCertificate(certificate: doctorCertificateSchema, db: AsyncSession):
    await verify_DoctorCertificate(certificate, db)
    new_doctor_certificate = DoctorCertificate(
        doctor_id=certificate.doctor_id,
        certificate_id=certificate.certificate_id,
        archived_dateTime=certificate.archived_dateTime,
    )
    db.add(new_doctor_certificate)
    await db.commit()
    await db.refresh(new_doctor_certificate)
    return new_doctor_certificate