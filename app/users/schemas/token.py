from . import MSBaseSchema
from pydantic import EmailStr

class Token(MSBaseSchema):
    access_token: str
    token_type: str

class TokenData(MSBaseSchema):
    email: EmailStr
    name: str
    role: str