from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attached_permissions_boundary import AttachedPermissionsBoundary, AttachedPermissionsBoundaryDict
from .attached_policy import AttachedPolicy, AttachedPolicyDict
from .policy_detail import PolicyDetail, PolicyDetailDict
from .tag_model import TagModel, TagModelDict


class UserDetail(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the user. For more information about paths, see IAM identifiers in the IAM User Guide."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The friendly name identifying the user."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The stable and unique string identifying the user. For more information about IDs, see IAM identifiers in the IAM
    User Guide."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the user was created."""

    user_policy_list: Optional[list[PolicyDetail]] = Field(default=UNSET, alias="UserPolicyList")
    """A list of the inline policies embedded in the user."""

    group_list: Optional[list[str]] = Field(default=UNSET, alias="GroupList")
    """A list of IAM groups that the user is in."""

    attached_managed_policies: Optional[list[AttachedPolicy]] = Field(default=UNSET, alias="AttachedManagedPolicies")
    """A list of the managed policies attached to the user."""

    permissions_boundary: Optional[AttachedPermissionsBoundary] = Field(default=UNSET, alias="PermissionsBoundary")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are associated with the user. For more information about tagging, see Tagging IAM resources
    in the IAM User Guide."""


class UserDetailDict(TypedDict):
    path: NotRequired[str]
    user_name: NotRequired[str]
    user_id: NotRequired[str]
    arn: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    user_policy_list: NotRequired[list[PolicyDetailDict]]
    group_list: NotRequired[list[str]]
    attached_managed_policies: NotRequired[list[AttachedPolicyDict]]
    permissions_boundary: NotRequired[AttachedPermissionsBoundaryDict]
    tags: NotRequired[list[TagModelDict]]
