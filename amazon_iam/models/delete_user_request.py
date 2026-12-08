from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserRequest(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the user to delete. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class DeleteUserRequestDict(TypedDict):
    user_name: str
