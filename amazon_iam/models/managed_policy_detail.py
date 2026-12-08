from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .policy_version import PolicyVersion, PolicyVersionDict


class ManagedPolicyDetail(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The friendly name (not ARN) identifying the policy."""

    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The stable and unique string identifying the policy. For more information about IDs, see IAM identifiers in the
    IAM User Guide."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the policy. For more information about paths, see IAM identifiers in the IAM User Guide."""

    default_version_id: Optional[str] = Field(default=UNSET, alias="DefaultVersionId")
    """The identifier for the version of the policy that is set as the default (operative) version. For more information
    about policy versions, see Versioning for managed policies in the IAM User Guide."""

    attachment_count: Optional[int] = Field(default=UNSET, alias="AttachmentCount")
    """The number of principal entities (users, groups, and roles) that the policy is attached to."""

    permissions_boundary_usage_count: Optional[int] = Field(default=UNSET, alias="PermissionsBoundaryUsageCount")
    """The number of entities (users and roles) for which the policy is used as the permissions boundary. For more
    information about permissions boundaries, see Permissions boundaries for IAM identities in the IAM User Guide."""

    is_attachable: Optional[bool] = Field(default=UNSET, alias="IsAttachable")
    """Specifies whether the policy can be attached to an IAM user, group, or role."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A friendly description of the policy."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the policy was created."""

    update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateDate")
    """The date and time, in ISO 8601 date-time format, when the policy was last updated. When a policy has only one
    version, this field contains the date and time when the policy was created. When a policy has more than one version,
    this field contains the date and time when the most recent policy version was created."""

    policy_version_list: Optional[list[PolicyVersion]] = Field(default=UNSET, alias="PolicyVersionList")
    """A list containing information about the versions of the policy."""


class ManagedPolicyDetailDict(TypedDict):
    policy_name: NotRequired[str]
    policy_id: NotRequired[str]
    arn: NotRequired[str]
    path: NotRequired[str]
    default_version_id: NotRequired[str]
    attachment_count: NotRequired[int]
    permissions_boundary_usage_count: NotRequired[int]
    is_attachable: NotRequired[bool]
    description: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    update_date: NotRequired[RFC3339DateTime]
    policy_version_list: NotRequired[list[PolicyVersionDict]]
