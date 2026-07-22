import logging

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User, UserRole
from app.models.house import House, HouseStatus
from app.models.tenant import Tenant
from app.schemas.tenant import TenantCreate,TenantUpdate
from app.utils.auth import hash_password


# logger
logger = logging.getLogger(__name__)


# register tenant
def register_tenant_service(
    tenant_data: TenantCreate,
    current_user,
    db: Session
):

    # check email already exists
    existing_user = db.query(User).filter(
        User.email == tenant_data.email
    ).first()

    if existing_user:
        logger.warning(f"Email already exists: {tenant_data.email}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists."
        )

    # check aadhaar already exists
    existing_tenant = db.query(Tenant).filter(
        Tenant.aadhaar_number == tenant_data.aadhaar_number
    ).first()

    if existing_tenant:
        logger.warning("Aadhaar number already exists.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Aadhaar number already exists."
        )

    # check house exists
    house = db.query(House).filter(
        House.id == tenant_data.house_id
    ).first()

    if not house:
        logger.warning(f"House not found. House ID: {tenant_data.house_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="House not found."
        )

    # owner can register tenant only for own house
    if current_user.role == UserRole.OWNER and house.owner_id != current_user.id:
        logger.warning(f"Unauthorized house access by User ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to register tenant for this house."
        )

    # check house availability
    if house.availability_status != HouseStatus.AVAILABLE:
        logger.warning(f"House is not available. House ID: {house.id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="House is not available."
        )

    # check active tenant already assigned
    active_tenant = db.query(Tenant).filter(
        Tenant.house_id == tenant_data.house_id,
        Tenant.is_active == True
    ).first()

    if active_tenant:
        logger.warning(f"House already occupied. House ID: {house.id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="House already has an active tenant."
        )

    # create tenant user
    user = User(
        name=tenant_data.name,
        email=tenant_data.email,
        password=hash_password(tenant_data.password),
        role=UserRole.TENANT
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    # create tenant profile
    tenant = Tenant(
        user_id=user.id,
        house_id=tenant_data.house_id,
        phone=tenant_data.phone,
        aadhaar_number=tenant_data.aadhaar_number,
        move_in_date=tenant_data.move_in_date,
        agreement_end_date=tenant_data.agreement_end_date
    )

    db.add(tenant)

    # update house status
    house.availability_status = HouseStatus.OCCUPIED

    db.commit()
    db.refresh(tenant)

    logger.info(f"Tenant registered successfully. Tenant ID: {tenant.id}")

    return {
        "message": "Tenant registered successfully.",
        "data": tenant
    }


# get all tenants
def get_tenants_service(
    current_user,
    db: Session
):

    if current_user.role == UserRole.ADMIN:

        tenants = db.query(Tenant).all()

    else:

        tenants = (
            db.query(Tenant)
            .join(House)
            .filter(House.owner_id == current_user.id)
            .all()
        )

    logger.info("Tenants retrieved successfully.")

    return {
        "message": "Tenants retrieved successfully.",
        "data": tenants
    }


# get tenant by id
def get_tenant_service(
    tenant_id: int,
    current_user,
    db: Session
):

    tenant = db.query(Tenant).filter(
        Tenant.id == tenant_id
    ).first()

    if not tenant:
        logger.warning(f"Tenant not found. Tenant ID: {tenant_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found."
        )

    # owner can view only own tenant
    if current_user.role == UserRole.OWNER:

        house = db.query(House).filter(
            House.id == tenant.house_id
        ).first()

        if house.owner_id != current_user.id:
            logger.warning(f"Unauthorized tenant access. User ID: {current_user.id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized to access this tenant."
            )

    logger.info(f"Tenant retrieved successfully. Tenant ID: {tenant.id}")

    return {
        "message": "Tenant retrieved successfully.",
        "data": tenant
    }

# update tenant
def update_tenant_service(
    tenant_id: int,
    tenant_data: TenantUpdate,
    current_user,
    db: Session
):

    # check tenant exists
    tenant = db.query(Tenant).filter(
        Tenant.id == tenant_id
    ).first()

    if not tenant:
        logger.warning(f"Tenant not found. Tenant ID: {tenant_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found."
        )

    # check house
    house = db.query(House).filter(
        House.id == tenant.house_id
    ).first()

    # owner can update only own tenant
    if current_user.role == UserRole.OWNER and house.owner_id != current_user.id:
        logger.warning(f"Unauthorized tenant update. User ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to update this tenant."
        )

    # check aadhaar already exists
    if tenant_data.aadhaar_number:

        existing_tenant = db.query(Tenant).filter(
            Tenant.aadhaar_number == tenant_data.aadhaar_number,
            Tenant.id != tenant_id
        ).first()

        if existing_tenant:
            logger.warning("Aadhaar number already exists.")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Aadhaar number already exists."
            )

    # update tenant details
    update_data = tenant_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(tenant, key, value)

    db.commit()
    db.refresh(tenant)

    logger.info(f"Tenant updated successfully. Tenant ID: {tenant.id}")

    return {
        "message": "Tenant updated successfully.",
        "data": tenant
    }


# delete tenant
def delete_tenant_service(
    tenant_id: int,
    current_user,
    db: Session
):

    # check tenant exists
    tenant = db.query(Tenant).filter(
        Tenant.id == tenant_id
    ).first()

    if not tenant:
        logger.warning(f"Tenant not found. Tenant ID: {tenant_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found."
        )

    # check house
    house = db.query(House).filter(
        House.id == tenant.house_id
    ).first()

    # owner can delete only own tenant
    if current_user.role == UserRole.OWNER and house.owner_id != current_user.id:
        logger.warning(f"Unauthorized tenant delete. User ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to delete this tenant."
        )

    # soft delete tenant
    tenant.is_active = False

    # deactivate login account
    tenant.user.is_active = False

    # make house available
    house.availability_status = HouseStatus.AVAILABLE

    db.commit()

    logger.info(f"Tenant deleted successfully. Tenant ID: {tenant.id}")

    return {
        "message": "Tenant deleted successfully."
    }
