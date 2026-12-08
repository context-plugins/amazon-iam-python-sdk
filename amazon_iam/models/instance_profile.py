from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .role import Role, RoleDict
from .tag_model import TagModel, TagModelDict


class InstanceProfile(SdkBaseModel):
    path: str = Field(alias="Path")
    """The path to the instance profile. For more information about paths, see IAM identifiers in the IAM User Guide."""

    instance_profile_name: str = Field(alias="InstanceProfileName")
    """The name identifying the instance profile."""

    instance_profile_id: str = Field(alias="InstanceProfileId")
    """The stable and unique string identifying the instance profile. For more information about IDs, see IAM
    identifiers in the IAM User Guide."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) specifying the instance profile. For more information about ARNs and how to use
    them in policies, see IAM identifiers in the IAM User Guide."""

    create_date: RFC3339DateTime = Field(alias="CreateDate")
    """The date when the instance profile was created."""

    roles: list[Role] = Field(alias="Roles")
    """The role associated with the instance profile."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the instance profile. For more information about tagging, see Tagging IAM
    resources in the IAM User Guide."""


class InstanceProfileDict(TypedDict):
    path: str
    instance_profile_name: str
    instance_profile_id: str
    arn: str
    create_date: RFC3339DateTime
    roles: list[RoleDict]
    tags: NotRequired[list[TagModelDict]]
