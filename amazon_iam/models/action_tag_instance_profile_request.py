from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionTagInstanceProfileRequest(SdkBaseModel):
    action: Literal["TagInstanceProfile"] = Field(default="TagInstanceProfile", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    instance_profile_name: str = Field(alias="InstanceProfileName")
    """The name of the IAM instance profile to which you want to add tags. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the IAM instance profile. Each tag consists of a key name and an
    associated value."""


class ActionTagInstanceProfileRequestDict(TypedDict):
    action: Literal["TagInstanceProfile"]
    version: Literal["2010-05-08"]
    instance_profile_name: str
    tags: list[TagModelDict]
