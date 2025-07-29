from app.users.schemas.appointment import CreateAppointment as CreateAppointmentSchema
from app.users.schemas.appointment import UpdateAppointmentStatus as UpdateAppointmentStatusSchema
from fastapi import APIRouter, Depends, HTTPException

from core.common.constants import RoleEnum
from core.services.appointment import createAppointments as createAppointmentService
from core.services.appointment import updateAppointmentStatus as updateAppointmentStatusService
from sqlalchemy.ext.asyncio import AsyncSession
from core.common.database import get_async_db_session
from core.services.oauth2 import authenticate_token
from core.services.role_base import require_role
from app.users.schemas.token import TokenData


appointment_router = APIRouter(
    prefix="/v2/appointment",
    tags=["Appointment"],
)

@appointment_router.post("/create", response_model=CreateAppointmentSchema)
async def create_appointment(
    request: CreateAppointmentSchema,
    required = Depends(require_role([RoleEnum.PATIENT, RoleEnum.DOCTOR, RoleEnum.ADMIN]))    ,
    db: AsyncSession = Depends(get_async_db_session),
):
    return await createAppointmentService(request, db)



@appointment_router.post("/{status}", response_model=CreateAppointmentSchema)
async def update_appointment_status(
        request: UpdateAppointmentStatusSchema,
        required : TokenData = Depends(authenticate_token),
        db: AsyncSession = Depends(get_async_db_session)
        ):
    if required.role == RoleEnum.ADMIN:
        pass
    elif required.role == RoleEnum.PATIENT:
        raise HTTPException(status_code=403, detail="You are not allowed to update appointment status")
    elif request.doctor_id != required.doctor_id:
        raise HTTPException(status_code=400, detail="you are not in charge of this patient")
    return await updateAppointmentStatusService(request, db)