from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.models.payment import PaymentStatus
from app.schemas.user import UserResponse


# base schema
class PaymentBase(BaseModel):
    payment_month: str = Field(..., min_length=3, max_length=20)
    amount: float = Field(..., gt=0)
    payment_date: date
    payment_method: str = Field(..., min_length=3, max_length=50)


# create payment
class PaymentCreate(PaymentBase):
    tenant_id: int


# update payment
class PaymentUpdate(BaseModel):
    payment_month: str | None = Field(default=None, min_length=3, max_length=20)
    amount: float | None = Field(default=None, gt=0)
    payment_date: date | None = None
    payment_method: str | None = Field(default=None, min_length=3, max_length=50)
    payment_status: PaymentStatus | None = None


# nested tenant response
class PaymentTenantResponse(BaseModel):
    id: int
    phone: str
    user: UserResponse

    model_config = ConfigDict(from_attributes=True)


# payment response
class PaymentResponse(PaymentBase):
    id: int
    payment_status: PaymentStatus
    tenant: PaymentTenantResponse

    model_config = ConfigDict(from_attributes=True)


# single payment response
class PaymentMessageResponse(BaseModel):
    message: str
    data: PaymentResponse

    model_config = ConfigDict(from_attributes=True)


# list payment response
class PaymentListResponse(BaseModel):
    message: str
    data: list[PaymentResponse]

    model_config = ConfigDict(from_attributes=True)