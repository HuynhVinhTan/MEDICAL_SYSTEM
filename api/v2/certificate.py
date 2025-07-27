from fastapi import APIRouter, Depends, status
from core.common.database import get_async_db_session
from app.users.schemas.certificate import createCertificates as certificateSchema
from sqlalchemy.ext.asyncio import AsyncSession
from core.services.certificate import createCertificate as createCertificateService
from core.services.doctorCertificate import createDoctorCertificate as createDoctorCertificateService
from app.users.schemas.doctorCertificate import createDoctorCertificate as DoctorCertificateSchema

certificate_router = APIRouter(
    prefix="/v2",
    tags=["Certificate"])

@certificate_router.post("/create/certificate", status_code=status.HTTP_201_CREATED)
async def createCertificate(certificate: certificateSchema, db: AsyncSession = Depends(get_async_db_session)):
    return await createCertificateService(certificate, db)

@certificate_router.post("/create/doctor/certificate",  status_code=status.HTTP_201_CREATED)
async def createDoctorCertificate(certificate: DoctorCertificateSchema, db: AsyncSession = Depends(get_async_db_session)):
    return await createDoctorCertificateService(certificate, db)