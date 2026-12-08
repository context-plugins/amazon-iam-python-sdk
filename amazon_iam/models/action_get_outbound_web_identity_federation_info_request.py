from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetOutboundWebIdentityFederationInfoRequest(SdkBaseModel):
    action: Literal["GetOutboundWebIdentityFederationInfo"] = Field(
        default="GetOutboundWebIdentityFederationInfo", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionGetOutboundWebIdentityFederationInfoRequestDict(TypedDict):
    action: Literal["GetOutboundWebIdentityFederationInfo"]
    version: Literal["2010-05-08"]
