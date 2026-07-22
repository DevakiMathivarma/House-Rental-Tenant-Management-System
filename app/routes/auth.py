from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.auth import TokenResponse
from app.schemas.user import CreateOwner, UserMessageResponse
from app.services.auth_service import register_owner_service, login_service
from app.utils.permissions import admin_required

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# register owner
@router.post(
    "/register",
    response_model=UserMessageResponse,
    status_code=201
)
def register_owner(
    owner_data: CreateOwner,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return register_owner_service(owner_data, db)


# login
@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return login_service(form_data, db)