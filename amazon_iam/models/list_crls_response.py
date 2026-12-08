from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crl_detail import CrlDetail, CrlDetailDict


class ListCrlsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that indicates where the output should continue from, if a previous request did not show all results. To
    get the next results, make the request again with this value."""

    crls: Optional[list[CrlDetail]] = UNSET
    """A list of certificate revocation lists (CRL)."""


class ListCrlsResponseDict(TypedDict):
    next_token: NotRequired[str]
    crls: NotRequired[list[CrlDetailDict]]
