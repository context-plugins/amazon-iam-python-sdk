from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDelegationRequestsRequest(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The owner ID to filter delegation requests by."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true. If you do not
    include this parameter, the number of items defaults to 100. Note that IAM may return fewer results, even when there
    are more results available. In that case, the IsTruncated response element returns true, and Marker contains a value
    to include in the subsequent call that tells the service where to continue from."""


class ListDelegationRequestsRequestDict(TypedDict):
    owner_id: NotRequired[str]
    marker: NotRequired[str]
    max_items: NotRequired[int]
