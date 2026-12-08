from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trust_anchor_detail import TrustAnchorDetail, TrustAnchorDetailDict


class TrustAnchorDetailResponse(SdkBaseModel):
    trust_anchor: TrustAnchorDetail = Field(alias="trustAnchor")


class TrustAnchorDetailResponseDict(TypedDict):
    trust_anchor: TrustAnchorDetailDict
