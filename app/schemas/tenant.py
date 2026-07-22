from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

from app.schemas.house import HouseResponse
from app.schemas.user import UserResponse


# base schema
class TenantBase(BaseModel):
    phone: str = Field(..., pattern=r"^[6-9]\d{9}$")
    aadhaar_number: str = Field(..., pattern=r"^\d{12}$")
    move_in_date: date
    agreement_end_date: date

    @model_validator(mode="after")
    def validate_agreement_dates(self):
        if self.agreement_end_date <= self.move_in_date:
            raise ValueError("agreement end date must be after move in date")
        return self


# create tenant
class TenantCreate(TenantBase):
    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=50)
    house_id: int


# update tenant
class TenantUpdate(BaseModel):
    phone: str | None = Field(default=None, pattern=r"^[6-9]\d{9}$")
    aadhaar_number: str | None = Field(default=None, pattern=r"^\d{12}$")
    move_in_date: date | None = None
    agreement_end_date: date | None = None
    house_id: int | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def validate_agreement_dates(self):
        if (
            self.move_in_date
            and self.agreement_end_date
            and self.agreement_end_date <= self.move_in_date
        ):
            raise ValueError("agreement end date must be after move in date")
        return self


# nested house response
class TenantHouseResponse(BaseModel):
    id: int
    house_name: str
    address: str
    house_type: str
    rent_amount: float
    availability_status: str

    model_config = ConfigDict(from_attributes=True)


# tenant response
class TenantResponse(TenantBase):
    id: int
    is_active: bool
    user: UserResponse
    house: TenantHouseResponse

    model_config = ConfigDict(from_attributes=True)


# single tenant response
class TenantMessageResponse(BaseModel):
    message: str
    data: TenantResponse

    model_config = ConfigDict(from_attributes=True)


# list tenant response
class TenantListResponse(BaseModel):
    message: str
    data: list[TenantResponse]

    model_config = ConfigDict(from_attributes=True)