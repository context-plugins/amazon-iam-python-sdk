from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisableOutboundWebIdentityFederationRequest(SdkBaseModel):
    action: Literal["DisableOutboundWebIdentityFederation"] = Field(
        default="DisableOutboundWebIdentityFederation", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionDisableOutboundWebIdentityFederationRequestDict(TypedDict):
    action: Literal["DisableOutboundWebIdentityFederation"]
    version: Literal["2010-05-08"]
