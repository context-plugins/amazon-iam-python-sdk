from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class Policy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The friendly name (not ARN) identifying the policy."""

    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The stable and unique string identifying the policy. For more information about IDs, see IAM identifiers in the
    IAM User Guide."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the policy. For more information about paths, see IAM identifiers in the IAM User Guide."""

    default_version_id: Optional[str] = Field(default=UNSET, alias="DefaultVersionId")
    """The identifier for the version of the policy that is set as the default version."""

    attachment_count: Optional[int] = Field(default=UNSET, alias="AttachmentCount")
    """The number of entities (users, groups, and roles) that the policy is attached to."""

    permissions_boundary_usage_count: Optional[int] = Field(default=UNSET, alias="PermissionsBoundaryUsageCount")
    """The number of entities (users and roles) for which the policy is used to set the permissions boundary. For more
    information about permissions boundaries, see Permissions boundaries for IAM identities in the IAM User Guide."""

    is_attachable: Optional[bool] = Field(default=UNSET, alias="IsAttachable")
    """Specifies whether the policy can be attached to an IAM user, group, or role."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A friendly description of the policy. This element is included in the response to the GetPolicy operation. It is
    not included in the response to the ListPolicies operation."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the policy was created."""

    update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateDate")
    """The date and time, in ISO 8601 date-time format, when the policy was last updated. When a policy has only one
    version, this field contains the date and time when the policy was created. When a policy has more than one version,
    this field contains the date and time when the most recent policy version was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the instance profile. For more information about tagging, see Tagging IAM
    resources in the IAM User Guide."""


class PolicyDict(TypedDict):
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
    tags: NotRequired[list[TagModelDict]]
