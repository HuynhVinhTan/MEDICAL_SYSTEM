from sqlalchemy.ext.asyncio import AsyncSession
from app.users.schemas.schedule import ScheduleDoctorCreate
from core.models import ScheduleDoctor
from fastapi import HTTPException, status
from core.services.query import verifier


async def create_schedule(schedule: ScheduleDoctorCreate, db: AsyncSession):
    db_verifier = verifier(db)
    if await db_verifier.schedule(schedule):
         raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                             detail="Schedule conflict detected. Please choose a different time slot.")

    new_schedule = ScheduleDoctor(
        doctor_id=schedule.doctor_id,
        start_time=schedule.start_time,
        end_time=schedule.end_time,
        note=schedule.note
    )
    db.add(new_schedule)
    await db.commit()
    await db.refresh(new_schedule)
    return new_schedule