import logging

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.house import House
from app.models.user import UserRole
from app.schemas.house import HouseCreate, HouseUpdate


# logger
logger = logging.getLogger(__name__)


# create house
def create_house_service(house_data: HouseCreate, current_user, db: Session):

    # check duplicate house name for owner
    existing_house = db.query(House).filter(
        House.house_name == house_data.house_name,
        House.owner_id == current_user.id
    ).first()

    if existing_house:
        logger.warning(f"House already exists: {house_data.house_name}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="House name already exists."
        )

    # create house
    house = House(
        house_name=house_data.house_name,
        address=house_data.address,
        rent_amount=house_data.rent_amount,
        house_type=house_data.house_type,
        owner_id=current_user.id
    )

    db.add(house)
    db.commit()
    db.refresh(house)

    logger.info(f"House created successfully. House ID: {house.id}")

    return {
        "message": "House created successfully.",
        "data": house
    }


# get all houses
def get_houses_service(current_user, db: Session):

    if current_user.role == UserRole.ADMIN:
        houses = db.query(House).all()
    else:
        houses = db.query(House).filter(
            House.owner_id == current_user.id
        ).all()

    logger.info("Houses retrieved successfully.")

    return {
        "message": "Houses retrieved successfully.",
        "data": houses
    }


# get house by id
def get_house_service(house_id: int, current_user, db: Session):

    house = db.query(House).filter(House.id == house_id).first()

    if not house:
        logger.warning(f"House not found. House ID: {house_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="House not found."
        )

    # owner can view only own house
    if current_user.role == UserRole.OWNER and house.owner_id != current_user.id:
        logger.warning(f"Unauthorized house access. User ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to access this house."
        )

    logger.info(f"House retrieved successfully. House ID: {house.id}")

    return {
        "message": "House retrieved successfully.",
        "data": house
    }


# update house
def update_house_service(house_id: int, house_data: HouseUpdate, current_user, db: Session):

    house = db.query(House).filter(House.id == house_id).first()

    if not house:
        logger.warning(f"House not found. House ID: {house_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="House not found."
        )

    # owner can update only own house
    if current_user.role == UserRole.OWNER and house.owner_id != current_user.id:
        logger.warning(f"Unauthorized update attempt. User ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to update this house."
        )

    # check duplicate house name
    if house_data.house_name:
        existing_house = db.query(House).filter(
            House.house_name == house_data.house_name,
            House.owner_id == current_user.id,
            House.id != house_id
        ).first()

        if existing_house:
            logger.warning(f"House name already exists: {house_data.house_name}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="House name already exists."
            )

    update_data = house_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(house, key, value)

    db.commit()
    db.refresh(house)

    logger.info(f"House updated successfully. House ID: {house.id}")

    return {
        "message": "House updated successfully.",
        "data": house
    }


# delete house
def delete_house_service(house_id: int, current_user, db: Session):

    house = db.query(House).filter(House.id == house_id).first()

    if not house:
        logger.warning(f"House not found. House ID: {house_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="House not found."
        )

    # owner can delete only own house
    if current_user.role == UserRole.OWNER and house.owner_id != current_user.id:
        logger.warning(f"Unauthorized delete attempt. User ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to delete this house."
        )

    db.delete(house)
    db.commit()

    logger.info(f"House deleted successfully. House ID: {house.id}")

    return {
        "message": "House deleted successfully."
    }