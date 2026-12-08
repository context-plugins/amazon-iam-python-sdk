from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionTagRoleRequest(SdkBaseModel):
    action: Literal["TagRole"] = Field(default="TagRole", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the IAM role to which you want to add tags. This parameter accepts (through its regex pattern) a
    string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also
    include any of the following characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the IAM role. Each tag consists of a key name and an associated
    value."""


class ActionTagRoleRequestDict(TypedDict):
    action: Literal["TagRole"]
    version: Literal["2010-05-08"]
    role_name: str
    tags: list[TagModelDict]
