from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.users.schemas.certificate import createCertificates as certificateSchema
from app.users.schemas.doctorCertificate import createDoctorCertificate as DoctorCertificateSchema
from core.common.constants import RoleEnum
from core.common.database import get_async_db_session
from core.services.certificate import createCertificate as createCertificateService
from core.services.doctorCertificate import createDoctorCertificate as createDoctorCertificateService
from core.services.role_base import require_role

certificate_router = APIRouter(
    prefix="/v2",
    tags=["Certificate"])


@certificate_router.post("/create/certificate", status_code=status.HTTP_201_CREATED)
async def createCertificate(certificate: certificateSchema,
                            required_role: str = Depends(require_role([RoleEnum.ADMIN])),
                            db: AsyncSession = Depends(get_async_db_session)):
    return await createCertificateService(certificate, db)


@certificate_router.post("/create/doctor/certificate", status_code=status.HTTP_201_CREATED)
async def createDoctorCertificate(certificate: DoctorCertificateSchema,
                                  required_role: str = Depends(require_role([RoleEnum.ADMIN, RoleEnum.DOCTOR])),
                                  db: AsyncSession = Depends(get_async_db_session)):
    return await createDoctorCertificateService(certificate, db)
