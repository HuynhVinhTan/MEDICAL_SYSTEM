from app.users.schemas.appointment import CreateAppointment, UpdateAppointmentStatus
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from sqlalchemy import select

from core.models import Appointment
from core.services.query import verifier


async def createAppointments(request: CreateAppointment, db: AsyncSession):
    verifier.validTimeFuture(request.appointment_at)
    new_appointment = Appointment(
        patient_id=request.patient_id,
        doctor_id=request.doctor_id,
        status=request.status,
        appointment_at=request.appointment_at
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



async def updateAppointmentStatus(request: UpdateAppointmentStatus, db: AsyncSession):
    request.status = request.status.lower()
    valid_statuses = ["confirmed", "cancelled", "completed"]
    if request.status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid status. Must be one of: {valid_statuses}"
        )
    stmt = select(Appointment).where(
        Appointment.patient_id == request.patient_id,
        Appointment.doctor_id == request.doctor_id
    )
    result = await db.execute(stmt)
    appointment = result.scalar()
    if not appointment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found."
        )

    appointment.status = request.status
    if request.status == "cancelled":
        appointment.cancel_reason = request.note
    elif request.status == "completed":
        appointment.diagnosis = request.diagnosis
        appointment.medical_notes = request.medical_notes
    elif request.status == "confirmed":
        verifier.validTimeFuture(appointment.appointment_at)

    try:
        await db.commit()
        await db.refresh(appointment)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid update operation. Foreign key constraint failed.",
        )
    except Exception:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected error while updating appointment status.",
        )
    return appointment