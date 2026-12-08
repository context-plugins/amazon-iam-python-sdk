from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRejectDelegationRequestRequest(SdkBaseModel):
    action: Literal["RejectDelegationRequest"] = Field(default="RejectDelegationRequest", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to reject."""

    notes: Optional[str] = Field(default=UNSET, alias="Notes")
    """Optional notes explaining the reason for rejecting the delegation request."""


class ActionRejectDelegationRequestRequestDict(TypedDict):
    action: Literal["RejectDelegationRequest"]
    version: Literal["2010-05-08"]
    delegation_request_id: str
    notes: NotRequired[str]
