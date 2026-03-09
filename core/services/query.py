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

async def verify_db(email: EmailStr, name: str, role: str, db: AsyncSession):
    query = select(User).where(User.email == email)
    result = await db.execute(query)
    user = result.scalar_one_or_none()
    if not user:
        return False
    if user.name.strip().lower() != name.strip().lower():
        return False
    if isinstance(user.role, RoleEnum):
        user_role = user.role.value  # Lấy ra string từ Enum
    else:
        user_role = str(user.role)
    if user_role != role:
        return False
    return True


async def verify_authention(username: str, password: str, db: AsyncSession):
    stmt = select(User).where(User.email == username)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    if not user:
        return None
    if not Hash.verify(password, user.password):
        return None
    return user


async def verify_schedule(schedule_add: ScheduleDoctorCreate, db: AsyncSession):
    if schedule_add.start_time >= schedule_add.end_time:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,detail="The start time cannot be greater than the end time")
    stmt = select(ScheduleDoctor).where(
        ScheduleDoctor.doctor_id == schedule_add.doctor_id,
        ScheduleDoctor.end_time <= schedule_add.start_time,
        ScheduleDoctor.start_time >= schedule_add.end_time)
    result = await db.execute(stmt)
    schedule = result.scalar_one_or_none()
    if schedule:
        return False
    return True


async def verify_DoctorCertificate(required: doctorCertificateSchema, db: AsyncSession):
    today = datetime.now(timezone.utc)
    if required.archived_dateTime > today:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                            detail="The day is in the future")
    stmt = select(DoctorCertificate).where(DoctorCertificate.doctor_id == required.doctor_id,
                                           DoctorCertificate.certificate_id == required.certificate_id)
    result = await db.execute(stmt)
    doctor_certificate = result.scalars().all()
    if doctor_certificate:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                            detail="Doctor certificate already exists")
    return None