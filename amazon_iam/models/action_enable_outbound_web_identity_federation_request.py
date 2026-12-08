from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionEnableOutboundWebIdentityFederationRequest(SdkBaseModel):
    action: Literal["EnableOutboundWebIdentityFederation"] = Field(
        default="EnableOutboundWebIdentityFederation", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionEnableOutboundWebIdentityFederationRequestDict(TypedDict):
    action: Literal["EnableOutboundWebIdentityFederation"]
    version: Literal["2010-05-08"]
