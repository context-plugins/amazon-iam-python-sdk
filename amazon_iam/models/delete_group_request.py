from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGroupRequest(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the IAM group to delete. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class DeleteGroupRequestDict(TypedDict):
    group_name: str
