from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user import User, UserDict


class CreateUserResponse(SdkBaseModel):
    user: Optional[User] = Field(default=UNSET, alias="User")


class CreateUserResponseDict(TypedDict):
    user: NotRequired[UserDict]
