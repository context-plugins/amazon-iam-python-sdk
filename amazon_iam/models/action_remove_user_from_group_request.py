from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveUserFromGroupRequest(SdkBaseModel):
    action: Literal["RemoveUserFromGroup"] = Field(default="RemoveUserFromGroup", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    group_name: str = Field(alias="GroupName")
    """The name of the group to update. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""

    user_name: str = Field(alias="UserName")
    """The name of the user to remove. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class ActionRemoveUserFromGroupRequestDict(TypedDict):
    action: Literal["RemoveUserFromGroup"]
    version: Literal["2010-05-08"]
    group_name: str
    user_name: str
