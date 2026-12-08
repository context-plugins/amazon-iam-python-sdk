from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_group import PolicyGroup, PolicyGroupDict
from .policy_role import PolicyRole, PolicyRoleDict
from .policy_user import PolicyUser, PolicyUserDict


class ListEntitiesForPolicyResponse(SdkBaseModel):
    policy_groups: Optional[list[PolicyGroup]] = Field(default=UNSET, alias="PolicyGroups")
    """A list of IAM groups that the policy is attached to."""

    policy_users: Optional[list[PolicyUser]] = Field(default=UNSET, alias="PolicyUsers")
    """A list of IAM users that the policy is attached to."""

    policy_roles: Optional[list[PolicyRole]] = Field(default=UNSET, alias="PolicyRoles")
    """A list of IAM roles that the policy is attached to."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""


class ListEntitiesForPolicyResponseDict(TypedDict):
    policy_groups: NotRequired[list[PolicyGroupDict]]
    policy_users: NotRequired[list[PolicyUserDict]]
    policy_roles: NotRequired[list[PolicyRoleDict]]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
