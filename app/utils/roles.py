from fastapi import Depends, HTTPException, status

from app.dependencies import get_current_user
from app.models.user import User


# Role Constants
ADMIN = "Admin"
OWNER = "Owner"
TENANT = "Tenant"


def require_admin(
    current_user: User = Depends(get_current_user)
):
    """
    Allow only Admin users.
    """
    if current_user.role != ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin can access this resource."
        )

    return current_user


def require_owner(
    current_user: User = Depends(get_current_user)
):
    """
    Allow only Owner users.
    """
    if current_user.role != OWNER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Owner can access this resource."
        )

    return current_user


def require_tenant(
    current_user: User = Depends(get_current_user)
):
    """
    Allow only Tenant users.
    """
    if current_user.role != TENANT:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Tenant can access this resource."
        )

    return current_user


def require_admin_or_owner(
    current_user: User = Depends(get_current_user)
):
    """
    Allow Admin or Owner.
    """
    if current_user.role not in [ADMIN, OWNER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin or Owner access required."
        )

    return current_user


def require_all_roles(
    current_user: User = Depends(get_current_user)
):
    """
    Allow any authenticated user.
    """
    return current_user