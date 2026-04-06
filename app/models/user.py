import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .common import Role, UserStatus


def _new_id() -> str:
    return str(uuid.uuid4())


class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    role: Role
    status: UserStatus = UserStatus.ACTIVE


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    role: Optional[Role] = None
    status: Optional[UserStatus] = None


class User(UserBase):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(default_factory=_new_id)
