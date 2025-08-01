from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.users.schemas.doctor import DoctorCreate
from core.common.database import get_async_db_session
from core.services.register import register_doctor as register_doctorServices

routerDoctor = APIRouter(
    prefix="/v2/doctor",
    tags=["Doctor"],
)

@routerDoctor.post("/register", status_code=status.HTTP_201_CREATED)
async def register_doctor(
    doctor: DoctorCreate,
    db: AsyncSession = Depends(get_async_db_session)
):
    return await register_doctorServices(doctor, db)
