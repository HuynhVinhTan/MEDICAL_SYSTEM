from sqlalchemy.ext.asyncio import AsyncSession

from core.common.constants import RoleEnum
from core.services.query import verifier



# async def viewInformation(user_id: int, role: RoleEnum, userRead , db: AsyncSession):
#     db_verifier = verifier(db)
#     patient = await db_verifier.checkUser(user_id, role)
#     return userRead.from_orm(patient)

from core.common.constants import RoleEnum
from core.common.schemas_map import schema_map

async def viewInformation(user_id: int, role: RoleEnum , db: AsyncSession):
    db_verifier = verifier(db)
    patient = await db_verifier.checkUser(user_id, role)
    userRead = schema_map.get(role)
    return userRead.from_orm(patient)