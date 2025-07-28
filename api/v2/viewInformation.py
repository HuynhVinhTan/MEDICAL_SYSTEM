from core.services.informationUser import viewInformation
from fastapi import APIRouter, Depends, status, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession

from core.common.constants import RoleEnum
from core.common.database import get_async_db_session
from app.users.schemas.patient import PatientRead
from app.users.schemas.admin import AdminRead
from app.users.schemas.doctor import DoctorRead

from typing import Union

router_viewInformation=APIRouter(
    prefix="/v2/information",
    tags=["View Information"],
)


@router_viewInformation.get("/{user_id}",
                   response_model=Union[PatientRead, DoctorRead, AdminRead],
                   status_code=status.HTTP_200_OK)
async def get_patient(
    user_id: int,
    role: RoleEnum ,
    db: AsyncSession = Depends(get_async_db_session)
):
        schema_map = {
            RoleEnum.PATIENT: PatientRead,
            RoleEnum.DOCTOR: DoctorRead,
            RoleEnum.ADMIN: AdminRead,
        }
        user_schema = schema_map.get(role)
        return await viewInformation(user_id, role, user_schema, db)