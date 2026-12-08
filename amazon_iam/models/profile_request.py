from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProfileRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the profile."""

    session_policy: Optional[str] = Field(default=UNSET, alias="sessionPolicy")
    """A session policy that applies to the trust boundary of the vended session credentials."""

    role_arns: Optional[list[str]] = Field(default=UNSET, alias="roleArns")
    """A list of IAM roles that this profile can assume in a temporary credential request."""

    managed_policy_arns: Optional[list[str]] = Field(default=UNSET, alias="managedPolicyArns")
    """A list of managed policy ARNs that apply to the vended session credentials."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    """Used to determine how long sessions vended using this profile are valid for. See the Expiration section of the
    CreateSession API documentation page for more details. In requests, if this value is not provided, the default value
    will be 3600."""

    accept_role_session_name: Optional[bool] = Field(default=UNSET, alias="acceptRoleSessionName")
    """Used to determine if a custom role session name will be accepted in a temporary credential request."""


class ProfileRequestDict(TypedDict):
    name: NotRequired[str]
    session_policy: NotRequired[str]
    role_arns: NotRequired[list[str]]
    managed_policy_arns: NotRequired[list[str]]
    duration_seconds: NotRequired[int]
    accept_role_session_name: NotRequired[bool]
