from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SendDelegationTokenRequest(SdkBaseModel):
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request for which to send the token."""


class SendDelegationTokenRequestDict(TypedDict):
    delegation_request_id: str
