from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUntagRoleRequest(SdkBaseModel):
    action: Literal["UntagRole"] = Field(default="UntagRole", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the IAM role from which you want to remove tags. This parameter accepts (through its regex pattern) a
    string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also
    include any of the following characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified
    role."""


class ActionUntagRoleRequestDict(TypedDict):
    action: Literal["UntagRole"]
    version: Literal["2010-05-08"]
    role_name: str
    tag_keys: list[str]
