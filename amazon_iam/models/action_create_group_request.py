from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateGroupRequest(SdkBaseModel):
    action: Literal["CreateGroup"] = Field(default="CreateGroup", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    path: Optional[str] = Field(default=UNSET, alias="Path")
    r"""The path to the group. For more information about paths, see IAM identifiers in the IAM User Guide. This
    parameter is optional. If it is not included, it defaults to a slash (/). This parameter allows (through its regex
    pattern) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and
    end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021) through the DEL
    character (\u007F), including most punctuation characters, digits, and upper and lowercased letters."""

    group_name: str = Field(alias="GroupName")
    """The name of the group to create. Do not include the path in this value. IAM user, group, role, and policy names
    must be unique within the account. Names are not distinguished by case. For example, you cannot create resources
    named both "MyResource" and "myresource"."""


class ActionCreateGroupRequestDict(TypedDict):
    action: Literal["CreateGroup"]
    version: Literal["2010-05-08"]
    path: NotRequired[str]
    group_name: str
