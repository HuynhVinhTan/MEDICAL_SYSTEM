from pydantic import EmailStr

from core.common.constants import RoleEnum
from core.schemas.base import MSBaseSchema


# class Token(MSBaseSchema):
#     access_token: str
#     token_type: str

class TokenData(MSBaseSchema):
    email: EmailStr
    name: str
    role: RoleEnum
