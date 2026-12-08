from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDelegatedAccessTokenRequest(SdkBaseModel):
    trade_in_token: str = Field(alias="TradeInToken")
    """The token to exchange for temporary Amazon Web Services credentials. This token must be valid and unexpired at
    the time of the request."""


class GetDelegatedAccessTokenRequestDict(TypedDict):
    trade_in_token: str
