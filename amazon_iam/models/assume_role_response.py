from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assumed_role_user import AssumedRoleUser, AssumedRoleUserDict
from .credentials import Credentials, CredentialsDict


class AssumeRoleResponse(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    assumed_role_user: Optional[AssumedRoleUser] = Field(default=UNSET, alias="AssumedRoleUser")
    packed_policy_size: Optional[int] = Field(default=UNSET, alias="PackedPolicySize")
    """A percentage value that indicates the packed size of the session policies and session tags combined passed in the
    request. The request fails if the packed size is greater than 100 percent, which means the policies and tags
    exceeded the allowed space."""

    source_identity: Optional[str] = Field(default=UNSET, alias="SourceIdentity")
    """The source identity specified by the principal that is calling the AssumeRole operation. You can require users to
    specify a source identity when they assume a role. You do this by using the sts:SourceIdentity condition key in a
    role trust policy. You can use source identity information in CloudTrail logs to determine who took actions with a
    role. You can use the aws:SourceIdentity condition key to further control access to Amazon Web Services resources
    based on the value of source identity. For more information about using source identity, see Monitor and control
    actions taken with assumed rol"""

    session_token_utilization: Optional[int] = Field(default=UNSET, alias="SessionTokenUtilization")
    session_token_size: Optional[int] = Field(default=UNSET, alias="SessionTokenSize")


class AssumeRoleResponseDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    assumed_role_user: NotRequired[AssumedRoleUserDict]
    packed_policy_size: NotRequired[int]
    source_identity: NotRequired[str]
    session_token_utilization: NotRequired[int]
    session_token_size: NotRequired[int]
