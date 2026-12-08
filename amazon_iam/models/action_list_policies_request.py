from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_usage_filter import PolicyUsageFilterOrStr
from .enums.scope import ScopeOrStr


class ActionListPoliciesRequest(SdkBaseModel):
    action: Literal["ListPolicies"] = Field(default="ListPolicies", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    scope: Optional[ScopeOrStr] = Field(default=UNSET, alias="Scope")
    """The scope to use for filtering the results. To list only Amazon Web Services managed policies, set Scope to AWS.
    To list only the customer managed policies in your Amazon Web Services account, set Scope to Local. This parameter
    is optional. If it is not included, or if it is set to All, all policies are returned."""

    only_attached: Optional[bool] = Field(default=UNSET, alias="OnlyAttached")
    """A flag to filter the results to only the attached policies. When OnlyAttached is true, the returned list contains
    only the policies that are attached to an IAM user, group, or role. When OnlyAttached is false, or when the
    parameter is not included, all policies are returned."""

    path_prefix: Optional[str] = Field(default=UNSET, alias="PathPrefix")
    r"""The path prefix for filtering the results. This parameter is optional. If it is not included, it defaults to a
    slash (/), listing all policies. This parameter allows (through its regex pattern) a string of characters consisting
    of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it
    can contain any ASCII character from the ! (\u0021) through the DEL character (\u007F), including most punctuation
    characters, digits, and upper and lowercased letters."""

    policy_usage_filter: Optional[PolicyUsageFilterOrStr] = Field(default=UNSET, alias="PolicyUsageFilter")
    """The policy usage method to use for filtering the results. To list only permissions policies, set
    PolicyUsageFilter to PermissionsPolicy. To list only the policies used to set permissions boundaries, set the value
    to PermissionsBoundary. This parameter is optional. If it is not included, all policies are returned."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true. If you do not
    include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when
    there are more results available. In that case, the IsTruncated response element returns true, and Marker contains a
    value to include in the subsequent call that tells the service where to continue from."""


class ActionListPoliciesRequestDict(TypedDict):
    action: Literal["ListPolicies"]
    version: Literal["2010-05-08"]
    scope: NotRequired[ScopeOrStr]
    only_attached: NotRequired[bool]
    path_prefix: NotRequired[str]
    policy_usage_filter: NotRequired[PolicyUsageFilterOrStr]
    marker: NotRequired[str]
    max_items: NotRequired[int]
