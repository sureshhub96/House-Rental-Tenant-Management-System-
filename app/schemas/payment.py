from pydantic import BaseModel, ConfigDict, Field
from datetime import date, datetime


class PaymentCreate(BaseModel):
    tenant_id: int
    payment_month: str
    amount: float = Field(gt=0)
    payment_date: date
    payment_method: str
    payment_status: str


class PaymentUpdate(BaseModel):
    payment_month: str | None = None
    amount: float | None = Field(default=None, gt=0)
    payment_date: date | None = None
    payment_method: str | None = None
    payment_status: str | None = None


class PaymentResponse(BaseModel):
    id: int
    tenant_id: int
    payment_month: str
    amount: float
    payment_date: date
    payment_method: str
    payment_status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)