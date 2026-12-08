from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_anchor_detail import TrustAnchorDetail, TrustAnchorDetailDict


class ListTrustAnchorsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that indicates where the output should continue from, if a previous request did not show all results. To
    get the next results, make the request again with this value."""

    trust_anchors: Optional[list[TrustAnchorDetail]] = Field(default=UNSET, alias="trustAnchors")
    """A list of trust anchors."""


class ListTrustAnchorsResponseDict(TypedDict):
    next_token: NotRequired[str]
    trust_anchors: NotRequired[list[TrustAnchorDetailDict]]
