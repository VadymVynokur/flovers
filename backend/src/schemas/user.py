from datetime import datetime

from pydantic import EmailStr

from src.models.enums import UserRole
from src.schemas.common import ORMModel


class UserRead(ORMModel):
    id: int
    email: EmailStr
    role: UserRole
    created_at: datetime
