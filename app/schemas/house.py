from pydantic import BaseModel, ConfigDict, Field
from app.models.house import HouseStatus
from app.schemas.user import UserResponse


# base schema
class HouseBase(BaseModel):
    house_name: str = Field(..., min_length=3, max_length=100)
    address: str = Field(..., min_length=5, max_length=255)
    rent_amount: float = Field(..., gt=0)
    house_type: str = Field(..., min_length=2, max_length=50)


# create house
class HouseCreate(HouseBase):
    pass


# update house
class HouseUpdate(BaseModel):
    house_name: str | None = Field(default=None, min_length=3, max_length=100)
    address: str | None = Field(default=None, min_length=5, max_length=255)
    rent_amount: float | None = Field(default=None, gt=0)
    house_type: str | None = Field(default=None, min_length=2, max_length=50)
    availability_status: HouseStatus | None = None


# nested owner response
class HouseOwnerResponse(BaseModel):
    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)


# house response
class HouseResponse(HouseBase):
    id: int
    availability_status: HouseStatus
    owner: HouseOwnerResponse

    model_config = ConfigDict(from_attributes=True)


# single house response
class HouseMessageResponse(BaseModel):
    message: str
    data: HouseResponse

    model_config = ConfigDict(from_attributes=True)


# list house response
class HouseListResponse(BaseModel):
    message: str
    data: list[HouseResponse]

    model_config = ConfigDict(from_attributes=True)