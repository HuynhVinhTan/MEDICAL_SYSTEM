from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from api.v2 import get_async_db_session
from app.users.schemas.admin import AdminCreate
from core.services.register import register_admin as register_adminServices

routerAdmin = APIRouter(
    prefix="/v2/admin",
    tags=["Admin"]
)


@routerAdmin.post("/register", status_code=status.HTTP_201_CREATED)
async def register_admin(
        admin: AdminCreate,
        db: AsyncSession = Depends(get_async_db_session)
):
    return await register_adminServices(admin, db)
