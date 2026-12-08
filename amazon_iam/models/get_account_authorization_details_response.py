from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_detail import GroupDetail, GroupDetailDict
from .managed_policy_detail import ManagedPolicyDetail, ManagedPolicyDetailDict
from .role_detail import RoleDetail, RoleDetailDict
from .user_detail import UserDetail, UserDetailDict


class GetAccountAuthorizationDetailsResponse(SdkBaseModel):
    user_detail_list: Optional[list[UserDetail]] = Field(default=UNSET, alias="UserDetailList")
    """A list containing information about IAM users."""

    group_detail_list: Optional[list[GroupDetail]] = Field(default=UNSET, alias="GroupDetailList")
    """A list containing information about IAM groups."""

    role_detail_list: Optional[list[RoleDetail]] = Field(default=UNSET, alias="RoleDetailList")
    """A list containing information about IAM roles."""

    policies: Optional[list[ManagedPolicyDetail]] = Field(default=UNSET, alias="Policies")
    """A list containing information about managed policies."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""


class GetAccountAuthorizationDetailsResponseDict(TypedDict):
    user_detail_list: NotRequired[list[UserDetailDict]]
    group_detail_list: NotRequired[list[GroupDetailDict]]
    role_detail_list: NotRequired[list[RoleDetailDict]]
    policies: NotRequired[list[ManagedPolicyDetailDict]]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
