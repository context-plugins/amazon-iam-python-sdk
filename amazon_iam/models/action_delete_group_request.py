from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteGroupRequest(SdkBaseModel):
    action: Literal["DeleteGroup"] = Field(default="DeleteGroup", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    group_name: str = Field(alias="GroupName")
    """The name of the IAM group to delete. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class ActionDeleteGroupRequestDict(TypedDict):
    action: Literal["DeleteGroup"]
    version: Literal["2010-05-08"]
    group_name: str
