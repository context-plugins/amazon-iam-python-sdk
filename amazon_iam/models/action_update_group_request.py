from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateGroupRequest(SdkBaseModel):
    action: Literal["UpdateGroup"] = Field(default="UpdateGroup", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    group_name: str = Field(alias="GroupName")
    """Name of the IAM group to update. If you're changing the name of the group, this is the original name. This
    parameter allows (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric
    characters with no spaces. You can also include any of the following characters: _+=,.@-"""

    new_path: Optional[str] = Field(default=UNSET, alias="NewPath")
    r"""New path for the IAM group. Only include this if changing the group's path. This parameter allows (through its
    regex pattern) a string of characters consisting of either a forward slash (/) by itself or a string that must begin
    and end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021) through the DEL
    character (\u007F), including most punctuation characters, digits, and upper and lowercased letters."""

    new_group_name: Optional[str] = Field(default=UNSET, alias="NewGroupName")
    """New name for the IAM group. Only include this if changing the group's name. IAM user, group, role, and policy
    names must be unique within the account. Names are not distinguished by case. For example, you cannot create
    resources named both "MyResource" and "myresource"."""


class ActionUpdateGroupRequestDict(TypedDict):
    action: Literal["UpdateGroup"]
    version: Literal["2010-05-08"]
    group_name: str
    new_path: NotRequired[str]
    new_group_name: NotRequired[str]
