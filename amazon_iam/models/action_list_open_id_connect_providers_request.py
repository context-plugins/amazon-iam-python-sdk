from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionListOpenIdConnectProvidersRequest(SdkBaseModel):
    action: Literal["ListOpenIDConnectProviders"] = Field(default="ListOpenIDConnectProviders", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionListOpenIdConnectProvidersRequestDict(TypedDict):
    action: Literal["ListOpenIDConnectProviders"]
    version: Literal["2010-05-08"]
