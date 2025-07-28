from core.common.constants import RoleEnum
from . import MSBaseSchema
from pydantic import EmailStr

class Token(MSBaseSchema):
    access_token: str
    refresh_token: str
    token_type: str

class TokenData(MSBaseSchema):
    email: EmailStr
    id: int
    name: str
    role: str