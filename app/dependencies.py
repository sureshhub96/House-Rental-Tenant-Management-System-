from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.oauth2 import oauth2_scheme, verify_access_token
from app.models.user import User


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    """
    Get the currently authenticated user.
    """

    payload = verify_access_token(token)

    user = (
        db.query(User)
        .filter(User.id == payload["user_id"])
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user


def admin_only(
    current_user: User = Depends(get_current_user)
):
    """
    Allow only Admin users.
    """

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin can access this resource."
        )

    return current_user


def owner_only(
    current_user: User = Depends(get_current_user)
):
    """
    Allow only Owner users.
    """

    if current_user.role != "Owner":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Owner can access this resource."
        )

    return current_user


def tenant_only(
    current_user: User = Depends(get_current_user)
):
    """
    Allow only Tenant users.
    """

    if current_user.role != "Tenant":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Tenant can access this resource."
        )

    return current_user


def admin_or_owner(
    current_user: User = Depends(get_current_user)
):
    """
    Allow Admin or Owner.
    """

    if current_user.role not in ["Admin", "Owner"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin or Owner access required."
        )

    return current_user


def all_authenticated_users(
    current_user: User = Depends(get_current_user)
):
    """
    Allow any authenticated user.
    """

    return current_user