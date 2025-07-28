from app.users.schemas import TokenData
from core.services.informationUser import viewInformation
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from core.common.constants import RoleEnum
from core.common.schemas_map import schema_map
from core.common.database import get_async_db_session
from app.users.schemas.patient import PatientRead
from app.users.schemas.admin import AdminRead
from app.users.schemas.doctor import DoctorRead
from core.services.query import verifier
from core.services.oauth2 import authenticate_token

from typing import Union

router_viewInformation=APIRouter(
    prefix="/v2/information",
    tags=["View Information"],
)


@router_viewInformation.get("/{user_id}",
                   response_model=Union[PatientRead, DoctorRead, AdminRead],
                   status_code=status.HTTP_200_OK)
async def viewInformationUser(
    target_user_id: int,
    target_role: RoleEnum,
    required : TokenData = Depends(authenticate_token),
    db: AsyncSession = Depends(get_async_db_session)
):
        await verifier.canViewUser(required.id, required.role, target_role, target_user_id)
        user_schema = schema_map.get(target_role)
        return await viewInformation(target_user_id, target_role, user_schema, db)