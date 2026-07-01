from fastapi import APIRouter, Depends

from src.api.dependencies import get_current_user
from src.models.user import User
from src.schemas.user import UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user
