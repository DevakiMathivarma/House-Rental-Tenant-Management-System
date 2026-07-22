from pydantic import BaseModel, ConfigDict


# login response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

    model_config = ConfigDict(from_attributes=True)