from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delegation_request import DelegationRequest, DelegationRequestDict


class ListDelegationRequestsResponse(SdkBaseModel):
    delegation_requests: Optional[list[DelegationRequest]] = Field(default=UNSET, alias="DelegationRequests")
    """A list of delegation requests that match the specified criteria."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When isTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="isTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items."""


class ListDelegationRequestsResponseDict(TypedDict):
    delegation_requests: NotRequired[list[DelegationRequestDict]]
    marker: NotRequired[str]
    is_truncated: NotRequired[bool]
