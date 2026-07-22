from fastapi import Depends, HTTPException, status

from app.models.user import UserRole
from app.utils.auth import get_current_active_user


# admin only
def admin_required(current_user=Depends(get_current_active_user)):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user


# owner only
def owner_required(current_user=Depends(get_current_active_user)):
    if current_user.role != UserRole.OWNER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Owner access required"
        )

    return current_user


# tenant only
def tenant_required(current_user=Depends(get_current_active_user)):
    if current_user.role != UserRole.TENANT:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tenant access required"
        )

    return current_user


# admin or owner
def admin_or_owner_required(current_user=Depends(get_current_active_user)):
    if current_user.role not in [UserRole.ADMIN, UserRole.OWNER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin or Owner access required"
        )

    return current_user