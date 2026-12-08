from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagUserRequest(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the IAM user from which you want to remove tags. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified
    user."""


class UntagUserRequestDict(TypedDict):
    user_name: str
    tag_keys: list[str]
