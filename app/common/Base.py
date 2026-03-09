from core.schemas.base import MSBaseSchema, MSTimestamp




class BaseTime(MSBaseSchema):
    created_at: MSTimestamp
    updated_at: MSTimestamp

    class Config:
        from_attributes = True