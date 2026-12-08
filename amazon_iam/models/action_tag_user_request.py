from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionTagUserRequest(SdkBaseModel):
    action: Literal["TagUser"] = Field(default="TagUser", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the IAM user to which you want to add tags. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the IAM user. Each tag consists of a key name and an associated
    value."""


class ActionTagUserRequestDict(TypedDict):
    action: Literal["TagUser"]
    version: Literal["2010-05-08"]
    user_name: str
    tags: list[TagModelDict]
