from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAcceptDelegationRequestRequest(SdkBaseModel):
    action: Literal["AcceptDelegationRequest"] = Field(default="AcceptDelegationRequest", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to accept."""


class ActionAcceptDelegationRequestRequestDict(TypedDict):
    action: Literal["AcceptDelegationRequest"]
    version: Literal["2010-05-08"]
    delegation_request_id: str
