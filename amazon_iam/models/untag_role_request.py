from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagRoleRequest(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The name of the IAM role from which you want to remove tags. This parameter accepts (through its regex pattern) a
    string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also
    include any of the following characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified
    role."""


class UntagRoleRequestDict(TypedDict):
    role_name: str
    tag_keys: list[str]
