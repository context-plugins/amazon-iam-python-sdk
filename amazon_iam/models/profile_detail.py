from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_mapping import AttributeMapping, AttributeMappingDict


class ProfileDetail(SdkBaseModel):
    profile_id: Optional[str] = Field(default=UNSET, alias="profileId")
    """The unique identifier of the profile."""

    profile_arn: Optional[str] = Field(default=UNSET, alias="profileArn")
    """The ARN of the profile."""

    name: Optional[str] = UNSET
    """The name of the profile."""

    require_instance_properties: Optional[bool] = Field(default=UNSET, alias="requireInstanceProperties")
    """Unused, saved for future use. Will likely specify whether instance properties are required in temporary
    credential requests with this profile."""

    enabled: Optional[bool] = UNSET
    """Indicates whether the profile is enabled."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon Web Services account that created the profile."""

    session_policy: Optional[str] = Field(default=UNSET, alias="sessionPolicy")
    """A session policy that applies to the trust boundary of the vended session credentials."""

    role_arns: Optional[list[str]] = Field(default=UNSET, alias="roleArns")
    """A list of IAM roles that this profile can assume in a temporary credential request."""

    managed_policy_arns: Optional[list[str]] = Field(default=UNSET, alias="managedPolicyArns")
    """A list of managed policy ARNs that apply to the vended session credentials."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The ISO-8601 timestamp when the profile was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The ISO-8601 timestamp when the profile was last updated."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    """Used to determine how long sessions vended using this profile are valid for. See the Expiration section of the
    CreateSession API documentation page for more details. In requests, if this value is not provided, the default value
    will be 3600."""

    accept_role_session_name: Optional[bool] = Field(default=UNSET, alias="acceptRoleSessionName")
    """Used to determine if a custom role session name will be accepted in a temporary credential request."""

    attribute_mappings: Optional[list[AttributeMapping]] = Field(default=UNSET, alias="attributeMappings")
    """A mapping applied to the authenticating end-entity certificate."""


class ProfileDetailDict(TypedDict):
    profile_id: NotRequired[str]
    profile_arn: NotRequired[str]
    name: NotRequired[str]
    require_instance_properties: NotRequired[bool]
    enabled: NotRequired[bool]
    created_by: NotRequired[str]
    session_policy: NotRequired[str]
    role_arns: NotRequired[list[str]]
    managed_policy_arns: NotRequired[list[str]]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    duration_seconds: NotRequired[int]
    accept_role_session_name: NotRequired[bool]
    attribute_mappings: NotRequired[list[AttributeMappingDict]]
