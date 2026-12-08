from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSendDelegationTokenRequest(SdkBaseModel):
    action: Literal["SendDelegationToken"] = Field(default="SendDelegationToken", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request for which to send the token."""


class ActionSendDelegationTokenRequestDict(TypedDict):
    action: Literal["SendDelegationToken"]
    version: Literal["2010-05-08"]
    delegation_request_id: str
