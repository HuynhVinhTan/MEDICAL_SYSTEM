from app.users.schemas.patient import PatientCreate
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from core.common.constants import RoleEnum
from core.common.database import get_async_db_session
from core.services.register import register_patient as register_patientService
from app.users.schemas.patient import PatientRead
from app.users.schemas.admin import AdminRead
from app.users.schemas.doctor import DoctorRead

from typing import Union

routerPatient = APIRouter(
    prefix="/v2/patient",
    tags=["Patient"]
)

@routerPatient.post("/register", status_code=status.HTTP_201_CREATED)
async def register_patient(
    patient: PatientCreate,
    db: AsyncSession = Depends(get_async_db_session)
):
    return await register_patientService(patient, db)


