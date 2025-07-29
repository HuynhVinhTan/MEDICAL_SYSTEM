from app.users.schemas.admin import AdminCreate

from core.services.register import register_admin as register_adminServices
from app.users.schemas.doctor import DoctorCreate
from core.services.register import register_doctor as register_doctorServices
from app.users.schemas.patient import PatientCreate
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from core.common.database import get_async_db_session
from core.services.register import register_patient as register_patientService


register = APIRouter(
    prefix="/v2/register",
    tags=["Register"]
)


from core.common.constants import GenderEnum
@register.post("/admin", status_code=status.HTTP_201_CREATED)
async def register_admin(
    admin: AdminCreate,
    db: AsyncSession = Depends(get_async_db_session)
):
    return await register_adminServices(admin, db)



@register.post("/doctor", status_code=status.HTTP_201_CREATED)
async def register_doctor(
    doctor: DoctorCreate,
    db: AsyncSession = Depends(get_async_db_session)
):
    return await register_doctorServices(doctor, db)



@register.post("/patient", status_code=status.HTTP_201_CREATED)
async def register_patient(
    patient: PatientCreate,
    db: AsyncSession = Depends(get_async_db_session)
):
    return await register_patientService(patient, db)