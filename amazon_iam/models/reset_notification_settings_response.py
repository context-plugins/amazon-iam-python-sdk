from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trust_anchor_detail import TrustAnchorDetail, TrustAnchorDetailDict


class ResetNotificationSettingsResponse(SdkBaseModel):
    trust_anchor: TrustAnchorDetail = Field(alias="trustAnchor")


class ResetNotificationSettingsResponseDict(TypedDict):
    trust_anchor: TrustAnchorDetailDict
