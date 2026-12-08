from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attached_permissions_boundary import AttachedPermissionsBoundary, AttachedPermissionsBoundaryDict
from .attached_policy import AttachedPolicy, AttachedPolicyDict
from .instance_profile import InstanceProfile, InstanceProfileDict
from .policy_detail import PolicyDetail, PolicyDetailDict
from .role_last_used import RoleLastUsed, RoleLastUsedDict
from .tag_model import TagModel, TagModelDict


class RoleDetail(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the role. For more information about paths, see IAM identifiers in the IAM User Guide."""

    role_name: Optional[str] = Field(default=UNSET, alias="RoleName")
    """The friendly name that identifies the role."""

    role_id: Optional[str] = Field(default=UNSET, alias="RoleId")
    """The stable and unique string identifying the role. For more information about IDs, see IAM identifiers in the IAM
    User Guide."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the role was created."""

    assume_role_policy_document: Optional[str] = Field(default=UNSET, alias="AssumeRolePolicyDocument")
    """The trust policy that grants permission to assume the role."""

    instance_profile_list: Optional[list[InstanceProfile]] = Field(default=UNSET, alias="InstanceProfileList")
    """A list of instance profiles that contain this role."""

    role_policy_list: Optional[list[PolicyDetail]] = Field(default=UNSET, alias="RolePolicyList")
    """A list of inline policies embedded in the role. These policies are the role's access (permissions) policies."""

    attached_managed_policies: Optional[list[AttachedPolicy]] = Field(default=UNSET, alias="AttachedManagedPolicies")
    """A list of managed policies attached to the role. These policies are the role's access (permissions) policies."""

    permissions_boundary: Optional[AttachedPermissionsBoundary] = Field(default=UNSET, alias="PermissionsBoundary")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the role. For more information about tagging, see Tagging IAM resources in
    the IAM User Guide."""

    role_last_used: Optional[RoleLastUsed] = Field(default=UNSET, alias="RoleLastUsed")


class RoleDetailDict(TypedDict):
    path: NotRequired[str]
    role_name: NotRequired[str]
    role_id: NotRequired[str]
    arn: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    assume_role_policy_document: NotRequired[str]
    instance_profile_list: NotRequired[list[InstanceProfileDict]]
    role_policy_list: NotRequired[list[PolicyDetailDict]]
    attached_managed_policies: NotRequired[list[AttachedPolicyDict]]
    permissions_boundary: NotRequired[AttachedPermissionsBoundaryDict]
    tags: NotRequired[list[TagModelDict]]
    role_last_used: NotRequired[RoleLastUsedDict]
