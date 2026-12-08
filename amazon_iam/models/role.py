from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attached_permissions_boundary import AttachedPermissionsBoundary, AttachedPermissionsBoundaryDict
from .role_last_used import RoleLastUsed, RoleLastUsedDict
from .source_role_template import SourceRoleTemplate, SourceRoleTemplateDict
from .tag_model import TagModel, TagModelDict


class Role(SdkBaseModel):
    path: str = Field(alias="Path")
    """The path to the role. For more information about paths, see IAM identifiers in the IAM User Guide."""

    role_name: str = Field(alias="RoleName")
    """The friendly name that identifies the role."""

    role_id: str = Field(alias="RoleId")
    """The stable and unique string identifying the role. For more information about IDs, see IAM identifiers in the IAM
    User Guide."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) specifying the role. For more information about ARNs and how to use them in
    policies, see IAM identifiers in the IAM User Guide guide."""

    create_date: RFC3339DateTime = Field(alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the role was created."""

    assume_role_policy_document: Optional[str] = Field(default=UNSET, alias="AssumeRolePolicyDocument")
    """The policy that grants an entity permission to assume the role."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the role that you provide."""

    max_session_duration: Optional[int] = Field(default=UNSET, alias="MaxSessionDuration")
    """The maximum session duration (in seconds) for the specified role. Anyone who uses the CLI, or API to assume the
    role can specify the duration using the optional DurationSeconds API parameter or duration-seconds CLI parameter."""

    permissions_boundary: Optional[AttachedPermissionsBoundary] = Field(default=UNSET, alias="PermissionsBoundary")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the role. For more information about tagging, see Tagging IAM resources in
    the IAM User Guide."""

    role_last_used: Optional[RoleLastUsed] = Field(default=UNSET, alias="RoleLastUsed")
    source_role_template: Optional[SourceRoleTemplate] = Field(default=UNSET, alias="SourceRoleTemplate")


class RoleDict(TypedDict):
    path: str
    role_name: str
    role_id: str
    arn: str
    create_date: RFC3339DateTime
    assume_role_policy_document: NotRequired[str]
    description: NotRequired[str]
    max_session_duration: NotRequired[int]
    permissions_boundary: NotRequired[AttachedPermissionsBoundaryDict]
    tags: NotRequired[list[TagModelDict]]
    role_last_used: NotRequired[RoleLastUsedDict]
    source_role_template: NotRequired[SourceRoleTemplateDict]
