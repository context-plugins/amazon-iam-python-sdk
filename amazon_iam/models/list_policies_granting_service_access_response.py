from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_policies_granting_service_access_entry import (
    ListPoliciesGrantingServiceAccessEntry,
    ListPoliciesGrantingServiceAccessEntryDict,
)


class ListPoliciesGrantingServiceAccessResponse(SdkBaseModel):
    policies_granting_service_access: list[ListPoliciesGrantingServiceAccessEntry] = Field(
        alias="PoliciesGrantingServiceAccess"
    )
    """A ListPoliciesGrantingServiceAccess object that contains details about the permissions policies attached to the
    specified identity (user, group, or role)."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""


class ListPoliciesGrantingServiceAccessResponseDict(TypedDict):
    policies_granting_service_access: list[ListPoliciesGrantingServiceAccessEntryDict]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
