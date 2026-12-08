from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateInstanceProfileRequest(SdkBaseModel):
    action: Literal["CreateInstanceProfile"] = Field(default="CreateInstanceProfile", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    instance_profile_name: str = Field(alias="InstanceProfileName")
    """The name of the instance profile to create. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    r"""The path to the instance profile. For more information about paths, see IAM Identifiers in the IAM User Guide.
    This parameter is optional. If it is not included, it defaults to a slash (/). This parameter allows (through its
    regex pattern) a string of characters consisting of either a forward slash (/) by itself or a string that must begin
    and end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021) through the DEL
    character (\u007F), including most punctuation characters, digits, and upper and lowercased letters."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that you want to attach to the newly created IAM instance profile. Each tag consists of a key name
    and an associated value. For more information about tagging, see Tagging IAM resources in the IAM User Guide. If any
    one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and
    the resource is not created."""


class ActionCreateInstanceProfileRequestDict(TypedDict):
    action: Literal["CreateInstanceProfile"]
    version: Literal["2010-05-08"]
    instance_profile_name: str
    path: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
