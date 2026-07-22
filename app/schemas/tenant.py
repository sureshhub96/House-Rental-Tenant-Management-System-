from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from datetime import date, datetime


class TenantCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    aadhaar_number: str
    house_id: int
    user_id: int
    move_in_date: date
    agreement_end_date: date

    @field_validator("agreement_end_date")
    @classmethod
    def validate_dates(cls, value, info):
        move_in = info.data.get("move_in_date")
        if move_in and value <= move_in:
            raise ValueError("Agreement end date must be after move-in date.")
        return value


class TenantUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    aadhaar_number: str | None = None
    house_id: int | None = None
    move_in_date: date | None = None
    agreement_end_date: date | None = None


class TenantResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    aadhaar_number: str
    house_id: int
    user_id: int
    move_in_date: date
    agreement_end_date: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)