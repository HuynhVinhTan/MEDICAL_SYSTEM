from sqlalchemy import select
from app.users.schemas.schedule import ScheduleDoctorCreate
from core.models import Patient
from core.models.user import User, Admin, Doctor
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

    async def validate_user_info(self, id: int, email: EmailStr, name: str, role: str):
        query = select(User).where(User.id == id, User.email == email, User.role == role)
        result = await self.db.execute(query)
        user = result.scalar_one_or_none()
        if not user:
            return False
        if user.name.strip().lower() != name.strip().lower():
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


    # @staticmethod
    # async def canViewUser( user_id: int, request_role: str, target_role: RoleEnum, target_id: int):
    #     if request_role == RoleEnum.ADMIN.value:
    #         return True
    #     elif request_role == RoleEnum.DOCTOR.value and target_role == RoleEnum.PATIENT:
    #         return True
    #     elif request_role == RoleEnum.DOCTOR.value and target_role == RoleEnum.DOCTOR:
    #         if user_id == target_id:
    #             return True
    #         else:
    #             raise HTTPException(status_code=403, detail="You do not have permission to view this user")
    #     else:
    #         if user_id == target_id:
    #             return True
    #         else:
    #             raise HTTPException(status_code=403, detail="You do not have permission to view this user")


    async def canViewUser(self, user_id: int, request_role: str, target_id: int):
        stmt = select(User).where(User.id == target_id)
        result = await self.db.execute(stmt)
        target_user = result.scalar_one_or_none()
        if not target_user:
            raise HTTPException(status_code=404, detail="User not found")
        target_role = target_user.role
        if request_role == RoleEnum.ADMIN.value:
            return target_role
        if user_id == target_id:
            return target_role
        if request_role == RoleEnum.DOCTOR.value and target_role == RoleEnum.PATIENT:
            return target_role
        raise HTTPException(status_code=403, detail="You do not have permission to view this user")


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



    async def checkUser(self, user_id: int, role: RoleEnum):
        stmt = select(User).where(User.id == user_id, User.role == role)
        result = await self.db.execute(stmt)
        user_info = result.scalar_one_or_none()
        if not user_info:
            raise HTTPException(status_code=404, detail="User not found")
        if role == RoleEnum.ADMIN :
            stmt = select(Admin).where(Admin.id == user_id)
        elif role == RoleEnum.DOCTOR:
            stmt = select(Doctor).where(Doctor.id == user_id)
        elif role == RoleEnum.PATIENT:
            stmt = select(Patient).where(Patient.id == user_id)
        else:
            raise HTTPException(status_code=400, detail="Invalid role")
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()
