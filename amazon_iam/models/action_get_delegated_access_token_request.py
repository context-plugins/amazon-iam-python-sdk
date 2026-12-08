from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetDelegatedAccessTokenRequest(SdkBaseModel):
    action: Literal["GetDelegatedAccessToken"] = Field(default="GetDelegatedAccessToken", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    trade_in_token: str = Field(alias="TradeInToken")
    """The token to exchange for temporary Amazon Web Services credentials. This token must be valid and unexpired at
    the time of the request."""


class ActionGetDelegatedAccessTokenRequestDict(TypedDict):
    action: Literal["GetDelegatedAccessToken"]
    version: Literal["2011-06-15"]
    trade_in_token: str
