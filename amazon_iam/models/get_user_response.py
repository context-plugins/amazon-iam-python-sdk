from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user import User, UserDict


class GetUserResponse(SdkBaseModel):
    user: User = Field(alias="User")


class GetUserResponseDict(TypedDict):
    user: UserDict
