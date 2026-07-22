import logging

from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.models.user import User, UserRole
from app.schemas.user import CreateOwner
from app.schemas.auth import TokenResponse
from app.utils.auth import hash_password, verify_password, create_access_token


# logger
logger = logging.getLogger(__name__)


# register owner service
def register_owner_service(owner_data: CreateOwner, db: Session):

    # check email already exists
    existing_user = db.query(User).filter(User.email == owner_data.email).first()

    if existing_user:
        logger.warning(f"Owner registration failed. Email already exists: {owner_data.email}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered."
        )

    # create owner
    owner = User(
        name=owner_data.name,
        email=owner_data.email,
        password=hash_password(owner_data.password),
        role=UserRole.OWNER
    )

    db.add(owner)
    db.commit()
    db.refresh(owner)

    logger.info(f"Owner created successfully. Owner ID: {owner.id}")

    return {
        "message": "Owner registered successfully.",
        "data": owner
    }


# login service
def login_service(form_data: OAuth2PasswordRequestForm, db: Session):

    # username contains email
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user:
        logger.warning(f"Login failed. Email not found: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    # verify password
    if not verify_password(form_data.password, user.password):
        logger.warning(f"Login failed. Incorrect password: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    # check account status
    if not user.is_active:
        logger.warning(f"Inactive user login attempt. User ID: {user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive."
        )

    # generate token
    access_token = create_access_token(
        data={
            "user_id": user.id,
            "role": user.role.value
        }
    )

    logger.info(f"User logged in successfully. User ID: {user.id}")

    return TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )