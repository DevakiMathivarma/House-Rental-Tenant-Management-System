from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.user import UserRole


# base schema
class UserBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr


# create owner
class CreateOwner(UserBase):
    password: str = Field(..., min_length=6, max_length=50)


# update owner
class UpdateOwner(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=6, max_length=50)
    is_active: bool | None = None


# nested user response
class UserResponse(UserBase):
    id: int
    role: UserRole
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


# message response
class UserMessageResponse(BaseModel):
    message: str
    data: UserResponse

    model_config = ConfigDict(from_attributes=True)


# list response
class UserListResponse(BaseModel):
    message: str
    data: list[UserResponse]

    model_config = ConfigDict(from_attributes=True)