from sqlalchemy.ext.asyncio import AsyncSession
from app.users.schemas.schedule import ScheduleDoctorCreate
from core.models import ScheduleDoctor
from fastapi import HTTPException, status
from core.services.query import verify

class schedule:
    async def create(requires: ScheduleDoctorCreate, db: AsyncSession):
        db_verify = verify(db)
        if await db_verify.schedule(requires):
             raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                 detail="Schedule conflict detected. Please choose a different time slot.")
    
        new_schedule = ScheduleDoctor(
            doctor_id=requires.doctor_id,
            start_time=requires.start_time,
            end_time=requires.end_time,
            note=requires.note
        )
        db.add(new_schedule)
        await db.commit()
        await db.refresh(new_schedule)
        return new_schedule