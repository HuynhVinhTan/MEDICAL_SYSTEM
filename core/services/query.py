from sqlalchemy import select
from app.users.schemas.schedule import ScheduleDoctorCreate
from core.models.user import User
from core.models.appointement import ScheduleDoctor
from pydantic import EmailStr
from sqlalchemy.ext.asyncio import AsyncSession
from core.utils.hashing import Hash
from core.common.constants import RoleEnum
from datetime import datetime, timezone
from fastapi import HTTPException, status
from app.users.schemas.doctorCertificate import createDoctorCertificate as doctorCertificateSchema
from core.models.certificate import DoctorCertificate



class verifier:
    def __init__(self, db: AsyncSession):
        self.db=db

    async def validate_user_info(self, email: EmailStr, name: str, role: str):
        query = select(User).where(User.email == email)
        result = await self.db.execute(query)
        user = result.scalar_one_or_none()
        if not user:
            return False
        if user.name.strip().lower() != name.strip().lower():
            return False
        if isinstance(user.role, RoleEnum):
            user_role = user.role.value
        else:
            user_role = str(user.role)
        if user_role != role:
            return False
        return True


    async def authention(self, username: str, password: str):
        stmt = select(User).where(User.email == username)
        result = await self.db.execute(stmt)
        user = result.scalar_one_or_none()
        if not user:
            return None
        if not Hash.verify(password, user.password):
            return None
        return user


    async def schedule(self, schedule_add: ScheduleDoctorCreate):
        if schedule_add.start_time >= schedule_add.end_time:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="The start time must be later than the end time")
        stmt = select(ScheduleDoctor).where(
            ScheduleDoctor.doctor_id == schedule_add.doctor_id,
            ScheduleDoctor.end_time <= schedule_add.start_time,
            ScheduleDoctor.start_time >= schedule_add.end_time)
        result = await self.db.execute(stmt)
        schedule = result.scalar_one_or_none()
        if schedule:
            return False
        return True


    @staticmethod
    def validDay(day: datetime):
        today = datetime.now(timezone.utc)
        if day > today:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="The day is in the future")
        return None


    async def DoctorCertificate(self, required: doctorCertificateSchema):
        verifier.validDay(required.archived_dateTime)
        stmt = select(DoctorCertificate).where(DoctorCertificate.doctor_id == required.doctor_id,
                                               DoctorCertificate.certificate_id == required.certificate_id)
        result = await self.db.execute(stmt)
        doctor_certificate = result.scalars().all()
        if doctor_certificate:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="Doctor certificate already exists")
        return None