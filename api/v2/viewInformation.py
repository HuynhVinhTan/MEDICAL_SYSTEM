from typing import Union

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.users.schemas import TokenData
from app.users.schemas.admin import AdminRead
from app.users.schemas.doctor import DoctorRead
from app.users.schemas.patient import PatientRead
from core.common.database import get_async_db_session
from core.services.informationUser import viewInformation
from core.services.oauth2 import authenticate_token
from core.services.query import verifier

router_viewInformation = APIRouter(
    prefix="/v2/information",
    tags=["View Information"],
)


@router_viewInformation.get("/{target_user_id}",
                            response_model=Union[PatientRead, DoctorRead, AdminRead],
                            status_code=status.HTTP_200_OK)
async def viewInformationUser(
        target_user_id: int,
        required: TokenData = Depends(authenticate_token),
        db: AsyncSession = Depends(get_async_db_session)
):
    db_verifier = verifier(db)
    target_role = await db_verifier.canViewUser(user_id=required.id, request_role=required.role,
                                                target_id=target_user_id)
    return await viewInformation(target_user_id, target_role, db)
