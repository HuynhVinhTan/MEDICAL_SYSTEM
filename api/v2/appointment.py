from app.users.schemas.appointment import CreateAppointment as CreateAppointmentSchema
from fastapi import APIRouter, Depends
from core.services.appointment import Appointments
from sqlalchemy.ext.asyncio import AsyncSession
from core.common.database import get_async_db_session


appointment_router = APIRouter(
    prefix="/v2/appointment",
    tags=["Appointment"],
)

@appointment_router.post("/create/{id}", response_model=CreateAppointmentSchema)
async def create_appointment(
    appointment: CreateAppointmentSchema,
    db: AsyncSession = Depends(get_async_db_session),
):
    db_appointment = Appointments(db)
    return await db_appointment.get_available_schedule_by_doctor(appointment)