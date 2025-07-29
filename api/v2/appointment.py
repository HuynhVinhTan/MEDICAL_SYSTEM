from app.users.schemas.appointment import CreateAppointment as CreateAppointmentSchema
from fastapi import APIRouter, Depends
from core.services.appointment import createAppointments as createAppointmentService
from sqlalchemy.ext.asyncio import AsyncSession
from core.common.database import get_async_db_session


appointment_router = APIRouter(
    prefix="/v2/appointment",
    tags=["Appointment"],
)

@appointment_router.post("/create", response_model=CreateAppointmentSchema)
async def create_appointment(
    appointment: CreateAppointmentSchema,
    db: AsyncSession = Depends(get_async_db_session),
):
    return await createAppointmentService(appointment, db)