from app.users.schemas.appointment import CreateAppointment
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

from core.models import Appointment
from core.services.query import verifier


async def createAppointments(appointment: CreateAppointment, db: AsyncSession):
    verifier.validTimeFuture(appointment.appointment_at)
    new_appointment = Appointment(
        patient_id=appointment.patient_id,
        doctor_id=appointment.doctor_id,
        status=appointment.status,
        appointment_at=appointment.appointment_at
    )
    db.add(new_appointment)
    try:
        await db.commit()
        await db.refresh(new_appointment)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid patient_id or doctor_id. Foreign key constraint failed.",
        )
    except Exception:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected error while creating appointment.",
        )
    return new_appointment
